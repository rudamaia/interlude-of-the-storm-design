"""Build a read-only design wiki. Never writes gameplay/Unity artifacts."""
import argparse
import base64
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
from approval_clauses import load_clause_index, validate_clause_index
from design_query import class_query
from design_resolver import group_slots, read as read_design, resolve_design

def read(path):
    """Compatibility helper for existing wiki tests and callers."""
    return read_design(ROOT, path)

def build_data():
    """Compatibility wrapper; consumers should use the shared resolver directly."""
    return resolve_design(ROOT)

def add_binding_review_status(data):
    """Keep unprojected action identities visible without publishing controls."""
    clauses = load_clause_index(ROOT)
    validate_clause_index(ROOT, clauses)
    for class_id, record in data['classes'].items():
        if not record['reviewed']:
            continue
        query = class_query(ROOT, data, class_id, validated_clauses=clauses)
        unmapped = query['provenance']['fieldCoverage']['unmappedFieldPointers']
        indexes = {int(pointer.split('/')[2]) for pointer in unmapped if pointer.startswith('/slots/')}
        if not indexes:
            continue
        record['unmappedBindingSkillIds'] = list(dict.fromkeys(
            skill_id for index in sorted(indexes)
            for skill_id in (record['slots'][index].get('sequenceIds') or [record['slots'][index]['id']])
        ))
        record['slots'] = [slot for index, slot in enumerate(record['slots']) if index not in indexes]
        record['bar'] = group_slots(record['slots'])


def load_icon_assets():
    assets=ROOT/'wiki/assets'
    result={}
    for kind in ('skills','gear','dyes'):
        images={}
        for path in sorted(assets.glob(kind+'-[0-9][0-9].json')):
            for sid,entry in json.loads(path.read_text()).items():
                assert sid not in images, f'duplicate {kind} {sid}'
                png=base64.b64decode(entry['png'],validate=True)
                assert png.startswith(b'\x89PNG\r\n\x1a\n'), f'not PNG: {sid}'
                blob=hashlib.sha1(b'blob '+str(len(png)).encode()+b'\0'+png).hexdigest()
                assert blob==entry['sha'], f'source blob mismatch: {sid}'
                images[sid]=png
        result[kind]=images
    return result

def main():
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'_site');a=p.parse_args()
    a.output.mkdir(parents=True,exist_ok=True)
    for name in ('styles.css','app.js'):
        shutil.copyfile(ROOT/'wiki'/name,a.output/name)
    data=build_data()
    add_binding_review_status(data)
    data['icons']={}
    for kind, images in load_icon_assets().items():
        dest=a.output/'icons'/kind
        dest.mkdir(parents=True,exist_ok=True)
        data['icons'][kind]=list(images)
        for sid,png in images.items(): (dest/(sid+'.png')).write_bytes(png)
    # Content-addressed URL for all scripts/styles, even when a deployed HTML
    # document is revisited from an older browser cache.
    payload=json.dumps(data,ensure_ascii=False,separators=(',',':'))
    digest=hashlib.sha256(payload.encode())
    for name in ('app.js','styles.css','index.html'):
        digest.update((ROOT/'wiki'/name).read_bytes())
    version=digest.hexdigest()[:12]
    data['buildVersion']=version
    (a.output/'data.js').write_text('window.DESIGN = '+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
    html=(ROOT/'wiki/index.html').read_text()
    for name in ('styles.css','data.js','app.js'):
        html=html.replace('"'+name+'"','"'+name+'?v='+version+'"')
    html=html.replace('<!-- BUILD_VERSION -->',' · version '+version)
    (a.output/'index.html').write_text(html)
    (a.output/'version.txt').write_text(version+'\n')
    (a.output/'.nojekyll').touch()
    print('Built design wiki:',a.output)

if __name__=='__main__': main()
