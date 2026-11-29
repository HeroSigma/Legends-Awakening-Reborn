"""All grotto floor tiles, Rowan choices/catch-up, and native Gym Gem gifts."""
from pathlib import Path
R=Path.cwd()
src=(R/'tools/la_world/storage/test_legends_grottos.py').read_text().split('\nstart(0)\n')[0]
extra=['FLAG_LA_ROWAN_STARTER','VAR_REGISTER_BIRCH_STATE','LOCALID_ROUTE110_ROWAN','SPECIES_TURTWIG','SPECIES_CHIMCHAR','SPECIES_PIPLUP','MON_DATA_SPECIES','MON_DATA_LEVEL','sizeof(struct Pokemon)']
gyms=['RustboroCity_Gym','DewfordTown_Gym','MauvilleCity_Gym','LavaridgeTown_Gym_1F','PetalburgCity_Gym','FortreeCity_Gym','MossdeepCity_Gym','SootopolisCity_Gym_1F']
moves=['ROCK_TOMB','BULK_UP','SHOCK_WAVE','OVERHEAT','FACADE','AERIAL_ACE','CALM_MIND','WATER_PULSE'];types=['ROCK','FIGHTING','ELECTRIC','FIRE','NORMAL','FLYING','PSYCHIC','WATER']
for m,t in zip(moves,types):extra+=['ITEM_TM_'+m,'ITEM_'+t+'_GEM','FLAG_RECEIVED_TM_'+m]
src=src.replace('names=[','names='+repr(extra)+'+[',1).replace('#include "constants/vars.h"','#include "constants/map_event_ids.h"'+chr(92)+'n#include "constants/vars.h"')
exec(compile(src,'repair_helpers','exec'))
D=R/'docs/features/hidden-grottos/repairs';D.mkdir(exist_ok=True)
def until(predicate,limit=14000,press=False):
 for i in range(limit):
  if predicate():return
  frames(1,1 if press and i%24<3 else 0)
 capture('failure');raise AssertionError(('timeout',hex(rd(symbols['gMain']+4)),rd(symbols['sLockFieldControls'],1),rd(symbols['sGlobalScriptContextStatus'],1)))
def wait_menu():
 for i in range(3000):
  if active('Task_HandleMultichoiceInput') is not None:return
  frames(1,1 if i%24<3 else 0)
 print('TASKS',[(hex(rd(symbols['gTasks']+j*40)),rd(symbols['gTasks']+j*40+4,1)) for j in range(16)],'MENU',hex(symbols['Task_HandleMultichoiceInput']), 'SCRIPT',hex(rd(symbols['sGlobalScriptContext']+8)),flush=True)
 capture('rowan_timeout');raise AssertionError('Rowan menu timeout')
checks=[]
start(0);invoke('FlagSet',c['FLAG_RECEIVED_SECRET_POWER'])
layouts={l['name'].removesuffix('_Layout'):l for l in json.loads((R/'data/layouts/layouts.json').read_text())['layouts']}
for name,l in layouts.items():
 if not name.startswith('SecretBase_'):continue
 d=json.loads((R/'data/maps'/name/'map.json').read_text());o=d['object_events'][0];g,n=maps[name]
 index=next(i for i,s in enumerate(sites) if interior(c[s['base']])==name)
 visit(index)
 a=(R/l['blockdata_filepath']).read_bytes();values=struct.unpack('<'+'H'*(len(a)//2),a)
 for i,v in enumerate(values):
  x,y=i%l['width'],i//l['width']
  if v&1023==0x20a:
   assert invoke('MapGridGetCollisionAt',x+7,y+7)==0,(name,x,y,'collision')
   assert invoke('MapGridGetMetatileBehaviorAt',x+7,y+7)==0,(name,x,y,'behavior')
 check('all_floor_tiles_walkable_'+name,True)
 check('no_old_holes_or_PC_'+name,not any(v&1023 in [0x214,0x222,0x223,0x220] for v in values))
 check('item_inside_room_'+name,(o['x'],o['y'])!=(d['warp_events'][0]['x'],d['warp_events'][0]['y']-2))
lib.shutdown()
def launch(label):
 # A native call wrapper supports reward routines that return to their caller.
 address=0x03007400
 code=bytes([4])+struct.pack('<I',symbols[label])+bytes([2])
 for i,v in enumerate(code):wr(address+i,v,1)
 invoke('ScriptContext_SetupScript',address)
def ended():return rd(symbols['sGlobalScriptContextStatus'],1)==2 and rd(symbols['sLockFieldControls'],1)==0 and rd(symbols['gMain']+4)==symbols['CB2_Overworld']|1
for idx,species in enumerate(['SPECIES_TURTWIG','SPECIES_CHIMCHAR','SPECIES_PIPLUP']):
 start(0);invoke('VarSet',c['VAR_REGISTER_BIRCH_STATE'],2)
 g,n=maps['Route110'];warp(g,n,10,80);frames(40)
 check('Rowan_catchup_present_'+species,invoke('GetObjectEventIdByLocalIdAndMap',c['LOCALID_ROUTE110_ROWAN'],n,g)<16)
 tap(64);tap(1)
 wait_menu();frames(20)
 if idx==0:
  tap(2);until(ended,press=True)
  check('cancel_awards_nothing',rd(symbols['gPartiesCount'],1)==0 and invoke('FlagGet',c['FLAG_LA_ROWAN_STARTER'])==0)
  tap(1);wait_menu();frames(20)
 for j in range(idx):frames(3,128);frames(14)
 tap(1);until(lambda:active('Task_HandleYesNoInput') is not None,press=True);frames(30)
 if idx==0:
  capture('rowan_preview');frames(3,2);frames(15)
  wait_menu();frames(20);tap(1)
  check('decline_confirmation_keeps_gift',rd(symbols['gPartiesCount'],1)==0)
  until(lambda:active('Task_HandleYesNoInput') is not None,press=True);frames(20)
 tap(1);until(ended,press=True);frames(60)
 check('correct_starter_'+species,rd(symbols['gPartiesCount'],1)==1 and invoke('GetMonData2',symbols['gParties'],c['MON_DATA_SPECIES'])==c[species])
 check('starter_level5_'+species,invoke('GetMonData2',symbols['gParties'],c['MON_DATA_LEVEL'])==5)
 check('receipt_'+species,invoke('FlagGet',c['FLAG_LA_ROWAN_STARTER'])==1)
 tap(1);frames(180);until(ended,press=True)
 check('no_duplicate_'+species,rd(symbols['gPartiesCount'],1)==1)
 warp(g,n,10,80);check('Rowan_catchup_finishes_'+species,invoke('GetObjectEventIdByLocalIdAndMap',c['LOCALID_ROUTE110_ROWAN'],n,g)>=16)
 lib.shutdown()
# Native gift-to-PC handling, including a completely full storage retry.
start(0);invoke('VarSet',c['VAR_REGISTER_BIRCH_STATE'],2)
for i in range(6):invoke('ScriptGiveMon',c['SPECIES_LUGIA'],20,0)
for box in range(invoke('GetStorageBoxCount')):
 for slot in range(30):invoke('StorageWriteMon',box,slot,symbols['gParties'])
g,n=maps['Route110'];warp(g,n,10,80);frames(30)
def choose_gift(index=0):
 invoke('ScriptContext_SetupScript',symbols['Route110_EventScript_RowanPartner'])
 wait_menu();frames(20)
 for i in range(index):frames(3,128);frames(14)
 tap(1);until(lambda:active('Task_HandleYesNoInput') is not None,press=True);frames(20);tap(1)
 until(ended,press=True);frames(30)
choose_gift()
check('full_PC_keeps_gift_pending',invoke('FlagGet',c['FLAG_LA_ROWAN_STARTER'])==0 and rd(symbols['gPartiesCount'],1)==6)
blank=0x03007600
for i in range(80):wr(blank+i,0,1)
invoke('StorageWriteMon',0,0,blank)
choose_gift(2)
check('full_party_sends_starter_to_PC',rd(symbols['gPartiesCount'],1)==6 and invoke('GetBoxMonDataAt',0,0,c['MON_DATA_SPECIES'])==c['SPECIES_PIPLUP'])
check('PC_gift_sets_receipt',invoke('FlagGet',c['FLAG_LA_ROWAN_STARTER'])==1)
check('save_Rowan_gift',invoke('TrySavingData',0)==1)
check('reload_Rowan_gift',invoke('LoadGameSave',0)==1)
check('Rowan_receipt_persists',invoke('FlagGet',c['FLAG_LA_ROWAN_STARTER'])==1)
lib.shutdown()
start(0)
reward_labels=['GiveRockTomb','GiveBulkUp','GiveShockWave2','GiveOverheat2','GiveFacade','GiveAerialAce2','GiveCalmMind2','GiveWaterPulse2']
for name,label,m,t in zip(gyms,reward_labels,moves,types):
 g,n=maps[name];warp(g,n,3,3)
 launch(name+'_EventScript_'+label);until(ended,press=True);frames(30)
 check(name+'_five_Gems',invoke('CountTotalItemQuantityInBag',c['ITEM_'+t+'_GEM'])==5)
 check(name+'_no_TM',invoke('CountTotalItemQuantityInBag',c['ITEM_TM_'+m])==0)
 check(name+'_receipt',invoke('FlagGet',c['FLAG_RECEIVED_TM_'+m])==1)
lib.shutdown()
(D/'validation.json').write_text(json.dumps(dict(checks=checks,user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),'floor, Rowan and Gym checks',flush=True)
