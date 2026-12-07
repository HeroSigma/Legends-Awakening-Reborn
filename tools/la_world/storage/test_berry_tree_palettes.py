"""All berry IDs and growth stages use matching palettes, with native Route111 evidence."""
from pathlib import Path
import json,struct,subprocess,tempfile,hashlib,shutil,re
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_pc_integration.py').read_text().split('start(0)')[0],'helpers','exec'))
D=R/'docs/fixes/berry-tree-palettes';D.mkdir(parents=True,exist_ok=True)
names=['NUM_BERRIES','BERRY_ID_RAZZ','BERRY_STAGE_BERRIES','BERRY_TREE_ROUTE_111_RAZZ_1','BERRY_TREE_ROUTE_111_RAZZ_2','sizeof(struct ObjectEvent)','offsetof(struct ObjectEvent,spriteId)','sizeof(struct Sprite)','offsetof(struct Sprite,callback)','sizeof(struct Berry)','offsetof(struct Berry,berryTreePaletteSlotTable)','OBJ_EVENT_PAL_TAG_NPC_1']
with tempfile.TemporaryDirectory() as td:
 td=Path(td);(td/'c.c').write_text('#include "global.h"\n#include "berry.h"\n#include "sprite.h"\n#include "constants/event_objects.h"\n#include "constants/berry.h"\nconst unsigned v[]={'+','.join(names)+'};')
 subprocess.run(['arm-none-eabi-gcc','-iquote','include','-mabi=apcs-gnu','-mthumb','-march=armv4t','-DMODERN=1','-DEMERALD','-std=gnu17','-c',str(td/'c.c'),'-o',str(td/'c.o')],check=True)
 subprocess.run(['arm-none-eabi-objcopy','-O','binary','--only-section=.rodata',str(td/'c.o'),str(td/'c.bin')],check=True)
 c=dict(zip(names,struct.unpack('<'+str(len(names))+'I',(td/'c.bin').read_bytes())))
checks=[]
def ck(n,v):checks.append(dict(test=n,passed=bool(v)));assert v,n
def capture(n):shutil.copy2(shot('berry_'+n),D/(n+'.png'))
start(0)
mg=json.loads((R/'data/maps/map_groups.json').read_text())
for g,gn in enumerate(mg['group_order']):
 if 'Route111' in mg[gn]:group=g;num=mg[gn].index('Route111');break
for t in ['BERRY_TREE_ROUTE_111_RAZZ_1','BERRY_TREE_ROUTE_111_RAZZ_2']:invoke('PlantBerryTree',c[t],c['BERRY_ID_RAZZ'],c['BERRY_STAGE_BERRIES'],False)
warp(group,num,22,7);frames(180)
objects=[]
for local in [6,7]:
 idx=invoke('GetObjectEventIdByLocalIdAndMap',local,num,group);ck('Route111 tree '+str(local)+' spawned',idx<16)
 obj=symbols['gObjectEvents']+idx*c['sizeof(struct ObjectEvent)'];sprite=symbols['gSprites']+rd(obj+c['offsetof(struct ObjectEvent,spriteId)'],1)*c['sizeof(struct Sprite)'];objects.append((obj,sprite));wr(sprite+c['offsetof(struct Sprite,callback)'],symbols['SpriteCallbackDummy']|1)
capture('fixed_razz')
# Recreate the previous lookup in disposable emulator RAM for the same two trees.
for obj,sprite in objects:invoke('UpdateSpritePalette',symbols['sObjectEventSpritePalettes']+2*8,sprite)
frames(1);capture('legacy_razz')
for obj,sprite in objects:invoke('SetBerryTreeGraphics',obj,sprite)
frames(3)
obj,sprite=objects[0]
for bid in range(1,c['NUM_BERRIES']+1):
 for stage in range(7):
  invoke('PlantBerryTree',c['BERRY_TREE_ROUTE_111_RAZZ_1'],bid,stage+1,False)
  invoke('SetBerryTreeGraphics',obj,sprite)
  pal=rd(sprite+4,2)>>12;tag=invoke('GetSpritePaletteTagByPaletteNum',pal)
  if stage>=2:
   entry=symbols['sBerryTreePalettes']+bid*8;expected=rd(entry+4,2);data=rd(entry)
  else:
   slots=rd(symbols['gBerries']+bid*c['sizeof(struct Berry)']+c['offsetof(struct Berry,berryTreePaletteSlotTable)']);expected=c['OBJ_EVENT_PAL_TAG_NPC_1']+rd(slots+stage,1)-2
   pi=next(i for i in range(256) if rd(symbols['sObjectEventSpritePalettes']+i*8+4,2)==expected);data=rd(symbols['sObjectEventSpritePalettes']+pi*8)
  ck('berry '+str(bid)+' stage '+str(stage)+' matching palette',tag==expected and all(rd(symbols['gPlttBufferUnfaded']+(256+pal*16+j)*2,2)==rd(data+j*2,2) for j in range(16)))
lib.shutdown()
(D/'validation.json').write_text(json.dumps(dict(checks=checks,user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),'berry palette checks',flush=True)
