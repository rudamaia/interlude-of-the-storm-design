"""Schema and reference checks for canonical source records and migrated overlays."""
import json
from pathlib import Path

from jsonschema import Draft202012Validator


def validate_core_source_records(root):
    root = Path(root)
    records = (
        ('Shared/class-hierarchy.json', 'Shared/schemas/class-hierarchy.schema.json'),
        ('Shared/source-acquisitions.json', 'Shared/schemas/source-acquisitions.schema.json'),
        ('Shared/knight-design.json', 'Shared/schemas/knight-design.schema.json'),
        ('Shared/fighter-reconciliation-rules.json', 'Shared/schemas/fighter-reconciliation.schema.json'),
        ('Shared/elven-fighter-design.json', 'Shared/schemas/elven-fighter-design.schema.json'),
    )
    loaded = {}
    errors = []
    for record_path, schema_path in records:
        data = json.loads((root / record_path).read_text(encoding='utf-8'))
        schema = json.loads((root / schema_path).read_text(encoding='utf-8'))
        Draft202012Validator.check_schema(schema)
        for error in Draft202012Validator(schema).iter_errors(data):
            location = '/'.join(str(part) for part in error.absolute_path)
            errors.append(f'{record_path}#{location}: {error.message}')
        loaded[record_path] = data

    # Every maintained family/policy overlay has a strict structural schema.
    # Discover pairs from the schema directory so fixtures and future records
    # can add a family without adding another special-case resolver branch.
    schema_dir = root / 'Shared/schemas'
    for schema_file in sorted(schema_dir.glob('*-design.schema.json')) + [
            schema_dir / 'fighter-composition.schema.json',
            schema_dir / 'global-design-rules.schema.json',
            schema_dir / 'self-buff-policy.schema.json',
            schema_dir / 'skill-policy-overrides.schema.json',
            schema_dir / 'tattoo-catalog.schema.json']:
        if not schema_file.exists():
            continue
        record_file = root / 'Shared' / (schema_file.name.removesuffix('.schema.json') + '.json')
        if record_file.relative_to(root).as_posix() in loaded or not record_file.exists():
            continue
        data = json.loads(record_file.read_text(encoding='utf-8'))
        schema = json.loads(schema_file.read_text(encoding='utf-8'))
        Draft202012Validator.check_schema(schema)
        relative = record_file.relative_to(root).as_posix()
        for error in Draft202012Validator(schema).iter_errors(data):
            location = '/'.join(str(part) for part in error.absolute_path)
            errors.append(f'{relative}#{location}: {error.message}')
        loaded[relative] = data
    if errors:
        raise ValueError('\n'.join(sorted(errors)))

    hierarchy = loaded['Shared/class-hierarchy.json']['classes']
    source = loaded['Shared/source-acquisitions.json']
    knight_shared = loaded['Shared/knight-design.json']['shared']
    reconciliation = loaded['Shared/fighter-reconciliation-rules.json']
    elf_design = loaded['Shared/elven-fighter-design.json']
    for class_key, record in hierarchy.items():
        if record['id'] != int(class_key):
            errors.append(f'class-hierarchy class key {class_key} does not match embedded id {record["id"]}')
        if record['parent'] is not None and str(record['parent']) not in hierarchy:
            errors.append(f'class-hierarchy class {class_key} has unknown parent {record["parent"]}')
    for class_key in hierarchy:
        seen = set()
        current = class_key
        while current in hierarchy:
            if current in seen:
                errors.append(f'class-hierarchy ancestry cycle includes class {current}')
                break
            seen.add(current)
            parent = hierarchy[current]['parent']
            if parent is None:
                break
            current = str(parent)
    for class_key, rows in source['classes'].items():
        if class_key not in hierarchy:
            errors.append(f'source-acquisitions class {class_key} is absent from class-hierarchy')
        for row_index, row in enumerate(rows):
            if str(row[0]) not in source['skills']:
                errors.append(f'source-acquisitions class {class_key} row {row_index} has unknown skill {row[0]}')
    for overlay_key in ('focusMindTalent', 'majestyBuff', 'sanctuaryEffect', 'darkAvengerLionheart'):
        overlay = knight_shared[overlay_key]
        if str(overlay['sourceId']) not in source['skills']:
            errors.append(f"knight-design {overlay_key} has unknown source skill {overlay['sourceId']}")
        for class_id in overlay['approvedTalentClasses']:
            if str(class_id) not in hierarchy:
                errors.append(f'knight-design {overlay_key} has unknown class {class_id}')
    for class_key, talent_set in reconciliation['approvedTalentSets'].items():
        if class_key not in hierarchy:
            errors.append(f'fighter-reconciliation approved talent set has unknown class {class_key}')
        for choice in talent_set['choices']:
            if 'sourceId' in choice and str(choice['sourceId']) not in source['skills']:
                errors.append(f"fighter-reconciliation talent set {class_key} has unknown source skill {choice['sourceId']}")
    for index, replacement in enumerate(reconciliation['approvedIndividualTalentReplacements']):
        if str(replacement['classId']) not in hierarchy:
            errors.append(f'fighter-reconciliation replacement {index} has unknown class {replacement["classId"]}')
        choice = replacement['choice']
        if 'sourceId' in choice and str(choice['sourceId']) not in source['skills']:
            errors.append(f'fighter-reconciliation replacement {index} has unknown source skill {choice["sourceId"]}')
    source_ids = set(source['skills'])
    class_ids = set(hierarchy)

    # Check the shared reference vocabulary used by family overlays. Context
    # keys are intentionally explicit; free-form historical prose is not parsed
    # as authority or treated as an identifier.
    source_reference_keys = {
        'sourceSkillId', 'sourceSkillIds', 'sourceId', 'sourceIds',
        'skillId', 'skillIds', 'excludedSourceIds', 'members',
    }
    class_reference_keys = {'classId', 'classIds', 'eligible'}

    def check_overlay_references(value, path, location=''):
        if isinstance(value, dict):
            for key, child in value.items():
                pointer = f'{location}/{key}'
                if key in source_reference_keys:
                    values = child if isinstance(child, list) else [child]
                    for value_id in values:
                        if type(value_id) is int and str(value_id) not in source_ids:
                            errors.append(f'{path}#{pointer} references unknown source skill {value_id}')
                if key in class_reference_keys:
                    values = child if isinstance(child, list) else [child]
                    for value_id in values:
                        if type(value_id) is int and str(value_id) not in class_ids:
                            errors.append(f'{path}#{pointer} references unknown class {value_id}')
                check_overlay_references(child, path, pointer)
        elif isinstance(value, list):
            for index, child in enumerate(value):
                check_overlay_references(child, path, f'{location}/{index}')

    for relative, data in loaded.items():
        if relative.startswith('Shared/') and relative not in {
                'Shared/class-hierarchy.json', 'Shared/source-acquisitions.json'}:
            check_overlay_references(data, relative)

    elf_classes = elf_design['classes']
    for class_key, overlay in elf_classes.items():
        if class_key not in hierarchy:
            errors.append(f'elven-fighter-design class {class_key} is absent from class-hierarchy')
        for field in ('kitFrom', 'naturalFrom', 'talentsFrom', 'auxFrom', 'cubicsFrom'):
            parent_id = overlay.get(field)
            if parent_id is not None and str(parent_id) not in hierarchy:
                errors.append(f'elven-fighter-design class {class_key} {field} references unknown class {parent_id}')
        skill_ids = []
        for field in ('removeNatural', 'addNatural', 'selectedActions', 'cubics'):
            skill_ids.extend(overlay.get(field, []))
        for binding in overlay.get('bindings', {}).values():
            if isinstance(binding, int):
                skill_ids.append(binding)
            elif isinstance(binding, dict):
                skill_ids.extend(binding.values())
        for talent in overlay.get('talents', []):
            if isinstance(talent, int):
                skill_ids.append(talent)
        for skill_id in skill_ids:
            if str(skill_id) not in source_ids:
                errors.append(f'elven-fighter-design class {class_key} references unknown source skill {skill_id}')
        for skill_key in overlay.get('weaponsBySkill', {}):
            if skill_key not in source_ids:
                errors.append(f'elven-fighter-design class {class_key} weapon predicate references unknown source skill {skill_key}')
    for class_id in elf_design['songGroups']['classIds']:
        if str(class_id) not in elf_classes:
            errors.append(f'elven-fighter-design song group class {class_id} has no class overlay')
    for group_key, group in elf_design['songGroups']['bindings'].items():
        for skill_id in group['members']:
            if str(skill_id) not in source_ids:
                errors.append(f'elven-fighter-design song group {group_key} references unknown source skill {skill_id}')
    rosters = []
    roster_ids = set()
    roster_count = 0
    roster_schema = json.loads((root / 'Shared/schemas/legacy-class-roster.schema.json').read_text(encoding='utf-8'))
    Draft202012Validator.check_schema(roster_schema)
    roster_validator = Draft202012Validator(roster_schema)
    for roster_path in ('HumanFighter/classes.json', 'DarkFighter/classes.json'):
        data = json.loads((root / roster_path).read_text(encoding='utf-8'))
        for error in roster_validator.iter_errors(data):
            location = '/'.join(str(part) for part in error.absolute_path)
            errors.append(f'{roster_path}#{location}: {error.message}')
        rosters.append((roster_path, data))
    if errors:
        raise ValueError('\n'.join(sorted(errors)))
    for roster_path, data in rosters:
        for record in data:
            class_key = str(record['id'])
            roster_count += 1
            if class_key in roster_ids:
                errors.append(f'{roster_path}: duplicate reviewed class id {class_key}')
            roster_ids.add(class_key)
            if class_key not in hierarchy:
                errors.append(f'{roster_path}: class {class_key} is absent from class-hierarchy')
                continue
            normalized_parent = None if record['parent'] in (-1, None) else record['parent']
            if normalized_parent != hierarchy[class_key]['parent']:
                errors.append(f'{roster_path}: class {class_key} parent differs from class-hierarchy')
            for field in ('passives', 'talents'):
                for skill_id in record[field]:
                    if str(skill_id) not in source_ids:
                        errors.append(f'{roster_path}: class {class_key} {field} has unknown skill {skill_id}')
            for slot_index, slot in enumerate(record['skills']):
                if str(slot['id']) not in source_ids:
                    errors.append(f'{roster_path}: class {class_key} slot {slot_index} has unknown skill {slot["id"]}')
    if errors:
        raise ValueError('\n'.join(sorted(errors)))
    if 'Shared/fighter-composition.json' in loaded:
        from fighter_templates import validate_composition
        validate_composition(loaded['Shared/fighter-composition.json'], source, hierarchy, roster_ids, elf_classes)
    return {'classes': len(hierarchy), 'acquisitionClasses': len(source['classes']), 'rosterClasses': roster_count,
            'sourceSkillIds': len(source['skills'])}
