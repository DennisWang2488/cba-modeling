import json, hashlib, collections
from pathlib import Path
base=Path(__file__).resolve().parents[1]
files=[p for p in sorted((base/'extract').glob('*.jsonl')) if p.name.count('.')==1]
rows=[json.loads(l) for p in files for l in p.read_text(encoding='utf-8').splitlines() if l.strip()]
manifest={str(p.relative_to(base)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (base/'extract').iterdir() if p.is_file()}
(base/'cleaning_work'/'original_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print('files',len(files),'rows',len(rows),'IDs',len({r['stmt_id'] for r in rows}))
for field in ['unit','denominator']:
 print(field,dict(collections.Counter(r['quantity'].get(field) for r in rows)))
print('frequency',dict(collections.Counter(r['time'].get('frequency') for r in rows)))
