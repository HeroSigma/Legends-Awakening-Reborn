"""Continue repairs old Route112 actor and template positions; completed access stays intact."""
from pathlib import Path
import json,hashlib,struct,subprocess,tempfile
R=Path.cwd()
h=(R/'tools/la_world/story/test_chimney_access_staging.py').read_text().split("setup();invoke")[0]
exec(compile(h,'helpers','exec'))
D=R/'docs/fixes/saved-cable-blockade';D.mkdir(parents=True,exist_ok=True)
names=['offsetof(struct SaveBlock1,objectEventTemplates)','sizeof(struct ObjectEventTemplate)','offsetof(struct ObjectEventTemplate,x)','offsetof(struct ObjectEventTemplate,y)','offsetof(struct ObjectEventTemplate,localId)']
with tempfile.TemporaryDirectory() as td:
 td=Path(td);(td/'c.c').write_text('#include "global.h"\nconst unsigned v[]={'+','.join(names)+'};')
 subprocess.run(['arm-none-eabi-gcc','-iquote','include','-mabi=apcs-gnu','-mthumb','-march=armv4t','-DMODERN=1','-DEMERALD','-c',str(td/'c.c'),'-o',str(td/'c.o')],check=True)
 subprocess.run(['arm-none-eabi-objcopy','-O','binary','--only-section=.rodata',str(td/'c.o'),str(td/'c.bin')],check=True)
 offsets=dict(zip(names,struct.unpack('<'+str(len(names))+'I',(td/'c.bin').read_bytes())))
setup();invoke('FlagClear',c['FLAG_HIDE_ROUTE_112_TEAM_MAGMA']);at('MAP_ROUTE112',28,29)
mid=c['MAP_ROUTE112'];objects=symbols['gObjectEvents'];sb=rd(symbols['gSaveBlock1Ptr'])
def actor(local):return invoke('GetObjectEventIdByLocalIdAndMap',local,mid&255,mid>>8)
def xy(idx):return rd(objects+idx*36+16,2)-7,rd(objects+idx*36+18,2)-7
def template(local):
 base=sb+offsets['offsetof(struct SaveBlock1,objectEventTemplates)'];size=offsets['sizeof(struct ObjectEventTemplate)']
 return next(base+i*size for i in range(64) if rd(base+i*size+offsets['offsetof(struct ObjectEventTemplate,localId)'],1)==local)
for blocked in [True,False]:
 invoke('FlagClear' if blocked else 'FlagSet',c['FLAG_HIDE_ROUTE_112_TEAM_MAGMA'])
 indices=[]
 for local,x in [(1,26),(6,27)]:
  idx=actor(local);indices.append(idx);check('guard exists '+str((blocked,local)),idx<16)
  for off in [12,16,20]:wr(objects+idx*36+off,x+7,2);wr(objects+idx*36+off+2,30+7,2)
  invoke('SetObjEventTemplateCoords',local,x,30)
 invoke('SaveObjectEvents')
 live=bytes(rd(objects+i,1) for i in range(16*36))
 invoke('LoadObjectEvents')
 for local,idx,x in zip([1,6],indices,[28,29]):
  expected=(x,27) if blocked else (x-2,30)
  check('Continue actor position '+str((blocked,local)),xy(idx)==expected)
  t=template(local)
  check('Continue cached template '+str((blocked,local)),(rd(t+offsets['offsetof(struct ObjectEventTemplate,x)'],2),rd(t+offsets['offsetof(struct ObjectEventTemplate,y)'],2))==expected)
 # Restore live sprite identities before running another field frame.
 for i,b in enumerate(live):wr(objects+i,b,1)
# Repeated loads are stable.
invoke('FlagClear',c['FLAG_HIDE_ROUTE_112_TEAM_MAGMA']);invoke('SaveObjectEvents');invoke('LoadObjectEvents')
check('repeat correction stable',all(xy(idx)==(x,27) for idx,x in zip(indices,[28,29])))
for i,b in enumerate(live):wr(objects+i,b,1)
lib.shutdown()
(D/'validation.json').write_text(json.dumps(dict(checks=checks,user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),'saved blockade checks',flush=True)
