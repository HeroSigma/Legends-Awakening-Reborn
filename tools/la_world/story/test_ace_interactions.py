"""Native ace voice resolution and real field greeting, isolated battery."""
from pathlib import Path
import json,struct,subprocess,tempfile,hashlib,shutil,re
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_pc_integration.py').read_text().split('start(0)')[0],'helpers','exec'))
D=R/'docs/features/ace-interactions';D.mkdir(parents=True,exist_ok=True)
roster=json.loads((R/'data/legends_character_aces.json').read_text())['characters']
species={v[k] for v in roster.values() for k in ['ace','field_species','later_story_ace'] if k in v}
species.update(['RALTS','KIRLIA','FLYGON','TORCHIC','COMBUSKEN','MUDKIP','MARSHTOMP','TREECKO','GROVYLE','SCEPTILE'])
names=['sizeof(struct ObjectEvent)','offsetof(struct ObjectEvent,graphicsId)','OBJ_EVENT_MON','OBJ_EVENT_MON_SHINY','OBJ_EVENT_GFX_VAR_B','VAR_OBJ_GFX_ID_B']+['SPECIES_'+v for v in sorted(species)]
with tempfile.TemporaryDirectory() as td:
 td=Path(td);(td/'c.c').write_text('#include "global.h"\n#include "constants/event_objects.h"\n#include "constants/vars.h"\nconst unsigned v[]={'+','.join(names)+'};')
 subprocess.run(['arm-none-eabi-gcc','-iquote','include','-mabi=apcs-gnu','-mthumb','-march=armv4t','-DMODERN=1','-DEMERALD','-std=gnu17','-c',str(td/'c.c'),'-o',str(td/'c.o')],check=True)
 subprocess.run(['arm-none-eabi-objcopy','-O','binary','--only-section=.rodata',str(td/'c.o'),str(td/'c.bin')],check=True)
 c=dict(zip(names,struct.unpack('<'+str(len(names))+'I',(td/'c.bin').read_bytes())))
checks=[]
def ck(n,v):checks.append(dict(test=n,passed=bool(v)));assert v,n
def rawstr(p):
 out=[]
 for i in range(100):
  b=rd(p+i,1)
  if b==255:return out
  out.append(b)
 raise AssertionError('unterminated voice')
def capture(n):shutil.copy2(shot('ace_'+n),D/(n+'.png'))
start(0)
mg=json.loads((R/'data/maps/map_groups.json').read_text())
for g,gn in enumerate(mg['group_order']):
 if 'OldaleTown' in mg[gn]:warp(g,mg[gn].index('OldaleTown'),5,9);break
obj=symbols['gObjectEvents'];gfxoff=c['offsetof(struct ObjectEvent,graphicsId)'];wr(symbols['gSelectedObjectEvent'],0,1)
original=rd(obj+gfxoff,2)
for sp in sorted(species):
 value=c['SPECIES_'+sp];wr(obj+gfxoff,value|c['OBJ_EVENT_MON']|c['OBJ_EVENT_MON_SHINY'],2)
 invoke('LegendsAces_PrepareInteraction')
 ck(sp+' exact visible cry species',rd(symbols['gSpecialVar_0x8004'],2)==value)
 voice=rawstr(symbols['gStringVar1']);ck(sp+' nonempty short voice',0<len(voice)<=24)
# The same variable sprite must follow the partner's current evolution.
for sp in ['TORCHIC','COMBUSKEN','BLAZIKEN']:
 invoke('VarSet',c['VAR_OBJ_GFX_ID_B'],c['SPECIES_'+sp]|c['OBJ_EVENT_MON']|c['OBJ_EVENT_MON_SHINY']);wr(obj+gfxoff,c['OBJ_EVENT_GFX_VAR_B'],2)
 invoke('LegendsAces_PrepareInteraction');ck(sp+' variable graphic resolution',rd(symbols['gSpecialVar_0x8004'],2)==c['SPECIES_'+sp])
for sp in ['PIKACHU','CHARIZARD','KIRLIA','SHARPEDO_MEGA','COMBUSKEN']:
 wr(obj+gfxoff,c['SPECIES_'+sp]|c['OBJ_EVENT_MON']|c['OBJ_EVENT_MON_SHINY'],2)
 invoke('ScriptContext_SetupScript',symbols['LegendsAces_Interact']);frames(150);capture(sp.lower())
 ck(sp+' displays message and waits',invoke('ArePlayerFieldControlsLocked')==1)
 for i in range(500):
  frames(1,1 if i%20<2 else 0)
  if i>20 and rd(symbols['sGlobalScriptContextStatus'],1)==2 and invoke('ArePlayerFieldControlsLocked')==0:break
 else:raise AssertionError('greeting did not finish '+sp)
 ck(sp+' greeting restores controls',invoke('ArePlayerFieldControlsLocked')==0)
wr(obj+gfxoff,original,2)
# Map authoring audit: each new entry exists, and shared story continuations remain explicit.
for placement in json.loads((D/'placements.json').read_text()):
 ck(placement['map']+' '+placement['local_id']+' linked',placement['script'] in symbols)
lib.shutdown()
(D/'validation.json').write_text(json.dumps(dict(checks=checks,user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),'ace interaction checks',flush=True)
