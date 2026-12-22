"""Read-only, source-grounded lookup for the pinned C6 skill catalog.

The catalog is evidence about the original game. It is not a grant or a
runtime balance resolver.
"""
import argparse
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET


class SkillSourceCatalog:
    """Cached index over pinned C6 shards and original acquisition records."""

    def __init__(self, root):
        self.root = Path(root)
        self.base = self.root / 'Reference/interlude-c6'
        self.manifest_path = self.base / 'index.json'
        manifest_bytes = self.manifest_path.read_bytes()
        self.manifest = json.loads(manifest_bytes)
        self.manifest_digest = hashlib.sha256(manifest_bytes).hexdigest()
        self.revision = self.manifest['revision']
        self._by_id = {}
        self._sources = {}
        self._table_locator_cache = {}
        for item in self.manifest['files']:
            path = self.root / item['path']
            raw = path.read_bytes()
            digest = hashlib.sha256(raw).hexdigest()
            payload = json.loads(raw)
            if payload.get('sourceRevision') != self.revision:
                raise ValueError(f"{item['path']}: source revision differs from manifest")
            self._sources[item['path']] = {
                'sourcePath': payload.get('sourcePath'),
                'contentDigest': digest,
            }
            for record in payload.get('skills', []):
                self._by_id.setdefault(record['id'], []).append((item['path'], record))
        self.acquisition_path = self.root / 'Shared/source-acquisitions.json'
        acquisition_bytes = self.acquisition_path.read_bytes()
        self.acquisitions_digest = hashlib.sha256(acquisition_bytes).hexdigest()
        self.acquisitions = json.loads(acquisition_bytes)

    def get(self, skill_id, rank=None):
        """Return source evidence for an ID; preserve table values as strings."""
        try:
            skill_id = int(skill_id)
        except (TypeError, ValueError):
            return {'status': 'unresolved', 'skillId': skill_id, 'reason': 'invalid skill ID'}
        matches = self._by_id.get(skill_id, [])
        if not matches:
            return {'status': 'missing', 'skillId': skill_id}
        if len(matches) != 1:
            return {'status': 'ambiguous', 'skillId': skill_id,
                    'locators': [self._locator(path, rec) for path, rec in matches]}
        path, record = matches[0]
        if skill_id not in self._table_locator_cache:
            self._table_locator_cache[skill_id] = self._table_locators(record)
        result = {
            'status': 'found', 'skillId': skill_id, 'name': record.get('name'),
            'levels': record.get('levels'), 'tables': record.get('tables', {}),
            'source': {
                'repository': self.manifest.get('sourceRepository'),
                'revision': self.revision,
                'manifestDigest': self.manifest_digest,
                'shardDigest': self._sources[path]['contentDigest'],
                'sourceFile': path,
                'xmlFile': self._sources[path]['sourcePath'],
                'xmlLocator': f"skill[@id='{skill_id}']",
                'tableLocators': self._table_locator_cache[skill_id],
            },
        }
        if rank is not None:
            try:
                rank = int(rank)
            except (TypeError, ValueError):
                return {'status': 'unresolved', 'skillId': skill_id,
                        'reason': f'invalid rank: {rank!r}', 'source': result['source']}
            if rank < 1:
                return {'status': 'unresolved', 'skillId': skill_id,
                        'reason': 'rank must be a positive integer', 'source': result['source']}
            rank_tables = {}
            for name, values in record.get('tables', {}).items():
                # A base rank never selects an enchantment table. Ignore
                # commented-out tables and ambiguous active XML names.
                locators = result['source']['tableLocators'].get(name, [])
                if (not name.lower().startswith('#ench') and len(locators) == 1
                        and rank <= min(len(values), record.get('levels', 0))):
                    rank_tables[name] = values[rank - 1]
            result['rank'] = {'rank': rank, 'values': rank_tables,
                              'inSkillLevelRange': rank <= record.get('levels', 0)}
            if rank > record.get('levels', 0):
                result['status'] = 'unresolved'
                result['reason'] = f'rank {rank} exceeds source skill levels {record.get("levels")}'
        return result

    def get_xml(self, skill_id):
        """Return the pinned original skill XML and provenance for one ID."""
        try:
            skill_id = int(skill_id)
        except (TypeError, ValueError):
            return {'status': 'unresolved', 'skillId': skill_id, 'reason': 'invalid skill ID'}
        matches = self._by_id.get(skill_id, [])
        if not matches:
            return {'status': 'missing', 'skillId': skill_id}
        if len(matches) != 1:
            return {'status': 'ambiguous', 'skillId': skill_id,
                    'locators': [self._locator(path, rec) for path, rec in matches]}
        path, record = matches[0]
        return {'status': 'found', 'skillId': skill_id, 'xml': record.get('xml'),
                'source': {'revision': self.revision, 'shardDigest': self._sources[path]['contentDigest'],
                           'sourceFile': path, 'xmlFile': self._sources[path]['sourcePath'],
                           'xmlLocator': f"skill[@id='{skill_id}']"}}

    @staticmethod
    def _table_locators(record):
        """Return 1-based XML table occurrences; repeated names stay distinct."""
        occurrences = {}
        locators = {}
        try:
            node = ET.fromstring(record.get('xml', ''))
        except ET.ParseError:
            return locators
        for table in node.iter('table'):
            name = table.attrib.get('name')
            if name is None:
                continue
            occurrences[name] = occurrences.get(name, 0) + 1
            locators.setdefault(name, []).append(
                f"skill[@id='{record['id']}']/table[@name='{name}'][{occurrences[name]}]")
        return locators

    def _locator(self, path, record):
        return {'sourceFile': path, 'xmlFile': self._sources[path]['sourcePath'],
                'xmlLocator': f"skill[@id='{record['id']}']"}

    def audit_tables(self):
        """Inspect active XML tables used by acquired skills and report conflicts."""
        acquired = {row[0] for rows in self.acquisitions['classes'].values() for row in rows}
        issues = []
        checked = 0
        for skill_id in sorted(acquired):
            matches = self._by_id.get(skill_id, [])
            if len(matches) != 1:
                issues.append({'skillId': skill_id, 'kind': 'unresolvedSkillIdentity'})
                continue
            path, record = matches[0]
            locator = self._locator(path, record)

            def report(kind, **details):
                issues.append({'skillId': skill_id, 'kind': kind, **details, 'source': locator})

            try:
                node = ET.fromstring(record.get('xml') or '')
            except ET.ParseError:
                report('invalidXml')
                continue
            checked += 1
            if node.get('id') != str(skill_id) or node.get('levels') != str(record.get('levels')):
                report('inconsistentIdentityOrRanks')
            tables = {}
            for table in node.iter('table'):
                name = table.get('name')
                if name:
                    tables.setdefault(name, []).append((table.text or '').split())
            tables_summary = record.get('tables', {})
            for name in sorted(tables.keys() | tables_summary.keys()):
                candidates = tables.get(name, [])
                if len(candidates) > 1:
                    report('ambiguousTable', table=name, xmlOccurrences=len(candidates))
                elif not candidates or not candidates[0] or tables_summary.get(name) != candidates[0]:
                    report('inconsistentTable', table=name)
        return {
            'status': 'issues' if issues else 'ok',
            'scope': 'Pinned XML and extracted tables of acquired skills',
            'skillIdsChecked': checked,
            'issues': issues,
        }

    def audit(self):
        """Crosswalk direct source acquisitions to source IDs and C6 ranks."""
        total = 0
        ids, pairs = set(), set()
        missing_ids, missing_ranks, ambiguous_ids, unresolved = [], [], [], []
        matched = 0
        status_cache = {}
        for class_id, entries in self.acquisitions.get('classes', {}).items():
            for index, row in enumerate(entries):
                total += 1
                if not isinstance(row, list) or len(row) != 4:
                    unresolved.append({'classId': class_id, 'rowIndex': index,
                                       'reason': 'expected [skillId, rank, sourceLevel, sp]', 'row': row})
                    continue
                sid, rank, level, sp = row
                item = {'classId': class_id, 'skillId': sid, 'rank': rank,
                        'sourceLevel': level, 'sp': sp, 'columns': self.acquisitions.get('columns')}
                if sid not in status_cache:
                    records = self._by_id.get(sid, [])
                    status_cache[sid] = ('missing', None) if not records else (
                        ('ambiguous', None) if len(records) != 1 else ('found', records[0][1]))
                source_status, record = status_cache[sid]
                if source_status == 'found' and (type(rank) is not int or rank < 1 or rank > record.get('levels', 0)):
                    source_status = 'unresolved'
                item['status'] = source_status
                if source_status == 'missing':
                    missing_ids.append(item)
                elif source_status == 'ambiguous':
                    ambiguous_ids.append(item)
                elif source_status == 'unresolved':
                    reason = ('invalid or nonpositive rank' if type(rank) is not int or rank < 1 else
                              f'rank {rank} exceeds source skill levels {record.get("levels")}')
                    missing_ranks.append({**item, 'reason': reason})
                else:
                    matched += 1
                ids.add(sid)
                pairs.add((sid, rank))
        return {
            'status': 'ok' if not (missing_ids or missing_ranks or ambiguous_ids or unresolved) else 'issues',
            'provenance': {'repository': self.manifest.get('sourceRepository'),
                           'revision': self.revision, 'manifestDigest': self.manifest_digest,
                           'acquisitionsDigest': self.acquisitions_digest,
                           'shardDigests': self._sources},
            'counts': {'acquisitionRows': total, 'matchedRows': matched,
                       'uniqueSkillIds': len(ids),
                       'uniqueSkillRanks': len(pairs),
                       'missingIds': len(missing_ids),
                       'missingRanks': len(missing_ranks), 'ambiguousIds': len(ambiguous_ids),
                       'unresolved': len(unresolved)},
            'missingIds': missing_ids, 'missingRanks': missing_ranks,
            'ambiguousIds': ambiguous_ids, 'unresolved': unresolved,
        }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    sub = parser.add_subparsers(dest='command', required=True)
    lookup = sub.add_parser('lookup', help='look up one source skill ID')
    lookup.add_argument('skill_id', type=int)
    lookup.add_argument('--rank', type=int)
    audit = sub.add_parser('audit', help='audit source-acquisition IDs and ranks')
    audit.add_argument('--tables', action='store_true', help='also check active XML rank tables')
    args = parser.parse_args(argv)
    catalog = SkillSourceCatalog(args.root)
    result = catalog.get(args.skill_id, args.rank) if args.command == 'lookup' else catalog.audit()
    if args.command == 'audit' and args.tables:
        result['rankTableAudit'] = catalog.audit_tables()
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if result.get('rankTableAudit', {}).get('status') == 'issues':
        return 1
    return 0 if result.get('status') in ('found', 'ok') else 1


if __name__ == '__main__':
    raise SystemExit(main())
