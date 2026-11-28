# SPDX-License-Identifier: GPL-3.0-only
import json
from pathlib import Path
root=Path(__file__).parent
cards=[]
ids=set(); names=set(); packs=set()
for path in sorted((root/'packs').glob('*.json')):
    pack=json.loads(path.read_text(encoding='utf-8'))
    pid=pack['pack_id']
    if pack['schema_version']!=1 or not isinstance(pid,str) or not pid or pid in packs or len(pack['cards'])!=50: raise ValueError(f'Invalid pack: {path}')
    packs.add(pid)
    for c in pack['cards']:
        if set(c)!= {'id','name','category','points','summary'} or any(not isinstance(c[k],str) or not c[k].strip() for k in ('id','name','category','summary')) or type(c['points']) is not int or not 1<=c['points']<=5: raise ValueError(f'Invalid card: {c}')
        name=c['name'].strip().casefold()
        if c['id'] in ids or name in names: raise ValueError(f'Duplicate: {c}')
        ids.add(c['id']); names.add(name); cards.append(c)
if not cards: raise ValueError('No packs found')
(root/'cardlist.json').write_text(json.dumps(cards,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(f'Compiled {len(cards)} cards from {len(packs)} packs; {sum(c["points"] for c in cards)} total points.')
