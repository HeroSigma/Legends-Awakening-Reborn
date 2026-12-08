"""Rival-only cap+1 signature slots, legal evolutions, runtime parties and cap safety."""
from pathlib import Path
import json,re,struct,hashlib
R=Path.cwd()
h=(R/'tools/la_world/storage/test_competitive_trainers.py').read_text().split('\nstart(0)')[0]
h=h.replace('names=[',"names=['TRAINERS_COUNT','DIFFICULTY_NORMAL','FLAG_SYS_GAME_CLEAR',",1)
exec(compile(h,'rival_helpers','exec'))
D=R/'docs/features/rival-ace-advantage';D.mkdir(parents=True,exist_ok=True)
manifest=json.loads((R/'docs/features/competitive-trainer-profiles.json').read_text())['profiles']
ids={n:int(v) for n,v in re.findall(r'#define (TRAINER_\w+)\s+(\d+)',(R/'include/constants/opponents.h').read_text())}
keys=[k for k in manifest if k.startswith(('TRAINER_BRENDAN_ROUTE_','TRAINER_MAY_ROUTE_','TRAINER_WALLY_')) or k in ['TRAINER_RED','TRAINER_LEAF','TRAINER_SILVER_RUSTBORO','TRAINER_BARRY_ROUTE_110']]
parent={sp:(p,int(lv)) for sp,p,lv in re.findall(r'\[SPECIES_(\w+)\] = \{ SPECIES_(\w+), (\d+) \}',(R/'src/data/wild_level_parents.h').read_text())}
spids={n:int(v) for n,v in re.findall(r'\b(SPECIES_\w+)\s*=\s*(\d+)',(R/'include/constants/species.h').read_text())}
# Use the compiler for species constants as this repository uses enum expressions.
import tempfile,subprocess
spnames=sorted({v for p in manifest.values() for v in p['species']}|set(parent)|{v[0] for v in parent.values()}|{'FLYGON','GALLADE'})
with tempfile.TemporaryDirectory() as td:
 td=Path(td);(td/'s.c').write_text('#include "global.h"\nconst unsigned v[]={'+','.join('SPECIES_'+v for v in spnames)+'};')
 subprocess.run(['arm-none-eabi-gcc','-iquote','include','-mabi=apcs-gnu','-mthumb','-march=armv4t','-DMODERN=1','-DEMERALD','-c',str(td/'s.c'),'-o',str(td/'s.o')],check=True)
 subprocess.run(['arm-none-eabi-objcopy','-O','binary','--only-section=.rodata',str(td/'s.o'),str(td/'s.bin')],check=True)
 spids=dict(zip(spnames,struct.unpack('<'+str(len(spnames))+'I',(td/'s.bin').read_bytes())))
def capped(sp,level):
 for i in range(10):
  ancestor=sp;legal=True
  for j in range(10):
   if ancestor not in parent:break
   p,lv=parent[ancestor]
   if level<lv:legal=False
   ancestor=p
  if legal or sp not in parent:return sp
  sp=parent[sp][0]
 raise AssertionError(sp)
start(0);invoke('FlagSet',c['FLAG_LA_RED_DEX_GIFTS'])
base=symbols['gTrainers']+c['DIFFICULTY_NORMAL']*c['TRAINERS_COUNT']*c['sizeof(struct Trainer)'];ms=c['sizeof(struct TrainerMon)'];ts=c['sizeof(struct Trainer)'];po=c['offsetof(struct Trainer,party)'];lo=c['offsetof(struct TrainerMon,lvl)'];so=c['offsetof(struct TrainerMon,species)']
observations=[]
for stage in range(10):
 if stage==9:
  invoke('FlagSet',c['FLAG_SYS_GAME_CLEAR']);invoke('FlagSet',c['FLAG_IS_CHAMPION'])
 cap=invoke('GetCurrentLevelCap');acelevel=min(100,cap+1)
 for key in keys:
  tid=ids[key];t=invoke('LegendsTrainer_Get',tid,base+tid*ts);check('expanded '+str((stage,key)),t!=base+tid*ts)
  team=rd(t+po);ace=team+5*ms
  check('ace cap+1 '+str((stage,key)),rd(ace+lo,1)==acelevel)
  desired='FLYGON' if stage==9 and key.startswith('TRAINER_WALLY_VR_') else manifest[key]['species'][5]
  check('legal evolved ace '+str((stage,key)),rd(ace+so,2)==spids[capped(desired,acelevel)])
  for j in range(6):check('context legality '+str((stage,key,j)),invoke('LegendsTrainer_MemberLegalForTrainer',tid,j,team+j*ms)==1)
  check('other five capped '+str((stage,key)),all(rd(team+j*ms+lo,1)<=cap for j in range(5)))
  check('bonus not available to other slots '+str((stage,key)),invoke('LegendsTrainer_MemberLegalForTrainer',tid,0,ace)==int(acelevel<=cap))
  check('strict player cap unchanged '+str((stage,key)),invoke('LegendsTrainer_MemberLegal',ace)==int(acelevel<=cap))
 # Exercise a real trainer party creation, not only profile metadata.
 tid=ids['TRAINER_SILVER_RUSTBORO'];t=invoke('LegendsTrainer_Get',tid,base+tid*ts);scratch=0x03007400
 invoke('CreateNPCTrainerPartyFromTrainer',scratch,t)
 check('runtime ace level '+str(stage),invoke('GetMonData2',scratch+500,c['MON_DATA_LEVEL'])==acelevel)
 check('player EXP cap retained '+str(stage),invoke('GetSoftLevelCapExpValue',cap,100)==0)
 for key in ['TRAINER_CALVIN_1','TRAINER_ROXANNE_1','TRAINER_MAXIE_MT_CHIMNEY','TRAINER_ARCHIE','TRAINER_STEVEN','TRAINER_WALLACE']:
  tid=ids[key];t=invoke('LegendsTrainer_Get',tid,base+tid*ts);team=rd(t+po)
  check('non-rival capped '+str((stage,key)),all(rd(team+j*ms+lo,1)<=cap and invoke('LegendsTrainer_MemberLegal',team+j*ms)==1 for j in range(6)))
 observations.append(dict(stage=stage,cap=cap,ace_level=acelevel))
 if stage<8:invoke('FlagSet',c['FLAG_BADGE01_GET']+stage)
lib.shutdown()
(D/'validation.json').write_text(json.dumps(dict(checks=checks,stages=observations,rival_profiles=len(keys),user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),'rival ace checks across',len(keys),'profiles',flush=True)
