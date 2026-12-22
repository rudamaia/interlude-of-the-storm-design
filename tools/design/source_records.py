"""Schema and reference checks for canonical source hierarchy/acquisition inputs."""
import json
from pathlib import Path

from jsonschema import Draft202012Validator


def validate_core_source_records(root):
    root = Path(root)
    records = (
        ('Shared/class-hierarchy.json', 'Shared/schemas/class-hierarchy.schema.json'),
        ('Shared/source-acquisitions.json', 'Shared/schemas/source-acquisitions.schema.json'),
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
    if errors:
        raise ValueError('\n'.join(sorted(errors)))

    hierarchy = loaded['Shared/class-hierarchy.json']['classes']
    source = loaded['Shared/source-acquisitions.json']
    for class_key, record in hierarchy.items():
        if record['id'] != int(class_key):
            errors.append(f'class-hierarchy class key {class_key} does not match embedded id {record["id"]}')
        if record['parent'] is not None and str(record['parent']) not in hierarchy:
            errors.append(f'class-hierarchy class {class_key} has unknown parent {record["parent"]}')
    for class_key, rows in source['classes'].items():
        if class_key not in hierarchy:
            errors.append(f'source-acquisitions class {class_key} is absent from class-hierarchy')
        for row_index, row in enumerate(rows):
            if str(row[0]) not in source['skills']:
                errors.append(f'source-acquisitions class {class_key} row {row_index} has unknown skill {row[0]}')
    if errors:
        raise ValueError('\n'.join(sorted(errors)))
    return {'classes': len(hierarchy), 'acquisitionClasses': len(source['classes']),
            'sourceSkillIds': len(source['skills'])}
