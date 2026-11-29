from pathlib import Path
import subprocess,struct,json,collections
R=Path.cwd();rom=(R/'pokeemerald.gba').read_bytes()
raw=subprocess.check_output(['arm-none-eabi-nm','-n','--defined-only','pokeemerald.elf'],text=True)
ss={p[2]:int(p[0],16) for line in raw.splitlines() if len(p:=line.split())==3}
def u32(a):return struct.unpack_from('<I',rom,a-0x08000000)[0]
def b(a):return rom[a-0x08000000]
def word(a,n):return struct.unpack_from('<'+('I' if n==4 else 'H'),rom,a-0x08000000)[0]
mg=json.loads((R/'data/maps/map_groups.json').read_text());bylayout=collections.defaultdict(list)
for gn in mg['group_order']:
 for name in mg[gn]:
  p=R/'data/maps'/name/'map.json'
  if p.exists():
   d=json.loads(p.read_text());bylayout[d['layout']].append(dict(name=name,type=d['map_type']))
results=[];errors=[];totals=collections.Counter()
for l in json.loads((R/'data/layouts/layouts.json').read_text())['layouts']:
 if l['id'] not in bylayout or l['name'] not in ss:continue
 totals['layouts']+=1
 a=ss[l['name']];frlg=b(a+24);primary=u32(a+16);secondary=u32(a+20);split=640 if frlg else 512
 attrs=[u32(primary+16),u32(secondary+16)]
 data=(R/l['blockdata_filepath']).read_bytes();values=struct.unpack('<'+'H'*(len(data)//2),data)
 water={0x10,0x11,0x12,0x13,0x15,0x19,0x1a,0x1b,0x22} if frlg else {0x10,0x11,0x12,0x13,0x14,0x15,0x19,0x22,0x2a}
 modes={x['type'] for x in bylayout[l['id']]}
 underwater=modes=={'MAP_TYPE_UNDERWATER'}
 bad=[];good=0;watercount=0
 try:
  for i,v in enumerate(values):
   tile=v&1023;kind=1 if tile>=split else 0;idx=tile-split if kind else tile
   behavior=word(attrs[kind]+idx*(4 if frlg else 2),4 if frlg else 2)&(511 if frlg else 255)
   if behavior not in water:continue
   watercount+=1
   if not underwater and (v>>10)&3==0 and v>>12!=1:
    bad.append(dict(x=i%l['width'],y=i//l['width'],before=v,behavior=behavior))
  totals['water_tiles']+=watercount;totals['underwater_tiles_exempt']+=watercount if underwater else 0
  if bad:results.append(dict(layout=l['id'],maps=bylayout[l['id']],path=l['blockdata_filepath'],frlg=bool(frlg),water_tiles=watercount,cells=bad))
 except Exception as e:errors.append(dict(layout=l['id'],error=str(e)))
report=dict(totals=dict(totals),affected=results,errors=errors)
(R/'.la_work/water-audit.json').write_text(json.dumps(report,indent=2)+'\n')
print('AUDIT',totals,'affected',len(results),'tiles',sum(len(x['cells']) for x in results),'errors',errors)
for x in results:print(','.join(m['name'] for m in x['maps'])[:130],len(x['cells']),dict(collections.Counter(c['before']>>12 for c in x['cells'])), 'FRLG',x['frlg'])
