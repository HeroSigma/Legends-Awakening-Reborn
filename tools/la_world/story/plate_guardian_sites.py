"""Generate Plate site metadata, and audit actor/floor/entry consistency without editing maps."""
from pathlib import Path
import argparse,json,struct,collections,textwrap
R=Path(__file__).resolve().parents[3]
d=json.loads((R/'data/legends_plate_guardians.json').read_text())
def wrap(t):
 lines=textwrap.wrap(t,32,break_long_words=False,break_on_hyphens=False)
 return ''.join(line+('\\n' if i%2==0 else '\\p') for i,line in enumerate(lines[:-1]))+lines[-1]
output='// Site order matches the existing Plate receipt flags.\nstatic const struct PlateSite sPlateSites[LEGENDS_PLATE_COUNT] = {\n'
for x in d['sites']:
 output+='    {'+x['map_constant']+', '+str(x['local_id'])+', '+str(x['level'])+', '+('TRUE' if x['postgame'] else 'FALSE')+', COMPOUND_STRING("'+wrap(x['location']+' '+x['detail']+'.')+'")},\n'
output+='};\nstatic const u8 sLeadOrder[] = {'+', '.join(map(str,d['lead_order']))+'};\n'
p=R/'src/data/legends_plate_sites.h'
args=argparse.ArgumentParser();args.add_argument('--write',action='store_true');args=args.parse_args()
if args.write:p.write_text(output)
assert p.read_text()==output,'regenerate with --write'
assert sorted(d['lead_order'])==list(range(17))
layouts={l['id']:l for l in json.loads((R/'data/layouts/layouts.json').read_text())['layouts']}
allmaps={}
for path in (R/'data/maps').glob('*/map.json'):
 m=json.loads(path.read_text());allmaps[m['id']]=m
adj={k:{v['map'] for v in m.get('connections') or [] if v.get('map') in allmaps}|{v['dest_map'] for v in m.get('warp_events') or [] if v.get('dest_map') in allmaps} for k,m in allmaps.items()}
seen={'MAP_LITTLEROOT_TOWN'};q=collections.deque(seen)
while q:
 for target in adj[q.popleft()]:
  if target not in seen:seen.add(target);q.append(target)
for i,x in enumerate(d['sites']):
 assert x['index']==i
 m=allmaps[x['map_constant']];assert x['map_constant'] in seen,(x['plate'],'disconnected world destination')
 assert m['name']==x['map']
 o=m['object_events'][x['local_id']-1]
 assert (o['x'],o['y'],o['elevation'])==(x['x'],x['y'],x['elevation'])
 assert o['graphics_id']=='OBJ_EVENT_GFX_SPECIES('+x['guardian']+')'
 assert o['flag']=='FLAG_TEMP_13'
 l=layouts[m['layout']];w=l['width'];h=l['height'];v=struct.unpack('<'+'H'*(w*h),(R/l['blockdata_filepath']).read_bytes())
 good=lambda a,b:0<=a<w and 0<=b<h and not ((v[b*w+a]>>10)&3)
 assert good(x['x'],x['y']) and good(x['x'],x['y']+1)
 seeds=set()
 for warp in m.get('warp_events',[]):
  for dx,dy in [(0,0),(0,1),(0,-1),(1,0),(-1,0)]:
   point=int(warp['x'])+dx,int(warp['y'])+dy
   if good(*point):seeds.add(point)
 for conn in m.get('connections') or []:
  edge=conn['direction']
  points=[(a,0 if edge=='up' else h-1) for a in range(w)] if edge in ['up','down'] else [(0 if edge=='left' else w-1,b) for b in range(h)]
  seeds.update(point for point in points if good(*point))
 reached=set(seeds);q=collections.deque(seeds)
 while q:
  a,b=q.popleft()
  for dx,dy in [(0,1),(0,-1),(1,0),(-1,0)]:
   point=a+dx,b+dy
   if point not in reached and good(*point):reached.add(point);q.append(point)
 assert (x['x'],x['y']+1) in reached,(x['plate'],'isolated floor component')
 # No old exit/trigger/pickup is occupied by the guardian.
 for event in m.get('warp_events',[])+m.get('coord_events',[])+m.get('bg_events',[]):
  assert (int(event['x']),int(event['y']))!=(x['x'],x['y']),(x['plate'],'overlapping event')
print('PASS: 17 manifest actors, metadata, floor approaches and connected map entries (collision graph; field-move/story gates preserved).')
