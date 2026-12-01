"""Native field/battle/receipt coverage for every authored Plate guardian and Arceus."""
from pathlib import Path
import json,struct,tempfile,subprocess,hashlib,shutil,re
R=Path.cwd()
source=(R/'tools/la_world/storage/test_legends_sos.py').read_text().split('checks=[]')[0]
manifest=json.loads((R/'data/legends_plate_guardians.json').read_text())
extra=['FLAG_SYS_GAME_CLEAR','FLAG_LA_MET_ARCEUS','FLAG_LA_LEGEND_PLATE_AWAKENED','FLAG_LA_BLANK_PLATE_RECEIVED','FLAG_TEMP_13','FLAG_TEMP_14','POCKET_ITEMS','sizeof(struct BagPocket)','LA_QUEST_PLATES','VAR_LA_OAK_STARTER','VAR_METEOR_FALLS_STATE','VAR_TEMP_1','SP_NAME_ARCEUS','FONT_NORMAL','CHAR_W','ITEMS_COUNT','offsetof(struct BattlePokemon,moves)','offsetof(struct BattlePokemon,pp)','offsetof(struct BattlePokemon,ability)','MOVE_NIGHT_SHADE']
extra+=['ITEM_'+s['plate'].upper()+'_PLATE' for s in manifest['sites']]+['ITEM_LEGEND_PLATE','ITEM_BLANK_PLATE']
extra+=['SPECIES_'+s['guardian'] for s in manifest['sites']]
source=source.replace('names=[','names='+repr(extra)+'+[').replace('#include "constants/vars.h"',r'#include "item.h"\n#include "text.h"\n#include "legends_quests.h"\n#include "constants/speaker_names.h"\n#include "constants/characters.h"\n#include "constants/vars.h"')
exec(compile(source,'helpers','exec'))
D=R/'docs/features/plate-guardian-chain';D.mkdir(parents=True,exist_ok=True)
checks=[]
def ck(n,v):
 checks.append(dict(test=n,passed=bool(v)))
 assert v,n
def until(fn,limit=24000,press=False):
 for i in range(limit):
  if fn():return
  frames(1,1 if press and i%20<2 else 0)
 capture('failure')
 raise AssertionError(('timeout',hex(rd(symbols['gMain']+4)),rd(symbols['sGlobalScriptContextStatus'],1)))
def capture(n):shutil.copy2(shot('chain_'+n),D/(n+'.png'))
def raw(p):
 a=[]
 for i in range(1000):
  v=rd(p+i,1)
  if v==255:return bytes(a)
  a.append(v)
 raise AssertionError('unterminated text')
def special(name,i=0):
 wr(symbols['gSpecialVar_0x8004'],i,2);invoke(name);return rd(symbols['gSpecialVar_Result'],2)
def qs(i):return invoke('LegendsPlates_QuestState',47+i)
def qty(s):return invoke('CountTotalItemQuantityInBag',c['ITEM_'+s.upper()+'_PLATE'])
mg=json.loads((R/'data/maps/map_groups.json').read_text())
def mapid(name):
 for g,gn in enumerate(mg['group_order']):
  if name in mg[gn]:return g,mg[gn].index(name)
 raise KeyError(name)
def oid(site):
 g,n=mapid(site['map']);return invoke('GetObjectEventIdByLocalIdAndMap',site['local_id'],n,g)
def visit(site):
 g,n=mapid(site['map']);warp(g,n,site['x'],site['y']+1);frames(30)
def talk(site):
 wr(symbols['gSpecialVar_LastTalked'],site['local_id'],2)
 wr(symbols['gSelectedObjectEvent'],oid(site),1)
 invoke('ScriptContext_SetupScript',symbols['LegendsPlates_Guardian'])
def field_idle():until(lambda:rd(symbols['sGlobalScriptContextStatus'],1)==2,press=True);frames(30)
def battle_ready():until(lambda:rd(symbols['gBattleMainFunc'])==symbols['HandleTurnActionSelectionState']|1,press=True);frames(20)
def burn(b):
 base=symbols['gBattleMons']+b*c['sizeof(struct BattlePokemon)']
 wr(base+c['offsetof(struct BattlePokemon,hp)'],1,2)
 wr(base+c['offsetof(struct BattlePokemon,status1)'],c['STATUS1_BURN'])
start(0)
first=manifest['sites'][3]
visit(first);ck('Meadow hidden before research',oid(first)>=16)
invoke('VarSet',c['VAR_LA_RIFT_TRACKER'],2);invoke('VarSet',c['VAR_LA_OAK_STARTER'],10)
invoke('VarSet',c['VAR_METEOR_FALLS_STATE'],2)
ck('research accepted',invoke('LegendsPlates_StartResearch')==1)
visit(first);ck('research alone keeps first lead gated by Birch',oid(first)>=16)
special('LegendsPlates_ActivateQuest',3)
visit(first);ck('first lead reveals Meadow',oid(first)<16)
talk(first);until(lambda:active('Task_HandleYesNoInput') is not None,press=True);frames(20);tap(2);field_idle()
ck('decline leaves guardian and active receipt',oid(first)<16 and qs(3)==1)
talk(first);until(lambda:active('Task_HandleYesNoInput') is not None,press=True);frames(20);tap(1);field_idle()
ck('two ready Pokemon required in actual field interaction',not rd(symbols['sSOS'],1) and qs(3)==1)
for flag in range(0x867,0x86F):invoke('FlagSet',flag)
for i in range(2):
 invoke('ScriptGiveMon',c['SPECIES_LUGIA'],100,0)
 for slot in range(4):invoke('SetMonMoveSlot',symbols['gParties']+100*i,c['MOVE_SPLASH'],slot)
# Fleeing from the generic field event must neither deliver a Plate nor hide its guardian.
talk(first);until(lambda:active('Task_HandleYesNoInput') is not None,press=True);frames(20);tap(1);battle_ready()
ck('native escape works',invoke('TryRunFromBattle',0)==1)
until(lambda:not rd(symbols['sSOS'],1),press=True);frames(180);field_idle()
ck('escape preserves retryable guardian',qs(3)==1 and qty('Meadow')==0 and oid(first)<16)
cap=symbols['gBagPockets']+c['POCKET_ITEMS']*c['sizeof(struct BagPocket)']+4
for step,index in enumerate(manifest['lead_order']):
 site=manifest['sites'][index];print('SITE',index,site['map'],flush=True)
 if site['postgame'] and not invoke('FlagGet',c['FLAG_SYS_GAME_CLEAR']):
  visit(site);ck('Sinnoh guardian hidden before League',oid(site)>=16)
  invoke('FlagSet',c['FLAG_SYS_GAME_CLEAR'])
 visit(site)
 ck(site['plate']+' actor visible for its lead',oid(site)<16)
 ck(site['plate']+' site and southern approach walkable',all(invoke('MapGridGetCollisionAt',site['x']+7,site['y']+7+dy)==0 for dy in [0,1]))
 capture(site['plate'].lower()+'_guardian')
 invoke('HealPlayerParty')
 for member in range(2):
  for slot in range(4):invoke('SetMonMoveSlot',symbols['gParties']+member*100,c['MOVE_NIGHT_SHADE'],slot)
 talk(site);until(lambda:active('Task_HandleYesNoInput') is not None,press=True);frames(20);tap(1);battle_ready()
 bm=symbols['gBattleMons']+c['sizeof(struct BattlePokemon)']
 ck(site['plate']+' actual battle species',rd(bm+c['offsetof(struct BattlePokemon,species)'],2)==c['SPECIES_'+site['guardian']])
 ck(site['plate']+' capture blocked',invoke('IsStoryBattleCaptureBlocked')==1)
 # Keep the deterministic one-turn field-return fixture from healing itself.
 # Production guardian moves are untouched; SOS reinforcement behavior is tested separately.
 for slot in range(4):
  invoke('SetMonMoveSlot',symbols['gParties']+600,c['MOVE_SPLASH'],slot)
  wr(bm+c['offsetof(struct BattlePokemon,moves)']+slot*2,c['MOVE_SPLASH'],2)
  wr(bm+c['offsetof(struct BattlePokemon,pp)']+slot,40,1)
 # A direct fixed-damage hit avoids status cures and Magic Guard in this return fixture.
 wr(bm+c['offsetof(struct BattlePokemon,ability)'],0,2)
 wr(bm+c['offsetof(struct BattlePokemon,hp)'],1,2)
 until(lambda:not rd(symbols['sSOS'],1),press=True);frames(180)
 if index==5:
  # Field return rebinds Bag pockets. Inject delivery pressure after that rebind.
  oldcap=rd(cap,2);wr(cap,oldcap&~1023,2)
 field_idle()
 if index==5:
  print('pending fixture',qs(index),oid(site),qty(site['plate']),flush=True)
  ck('full Bag leaves Fist reward pending and guardian present',qs(index)==2 and oid(site)<16 and qty(site['plate'])==0)
  wr(cap,oldcap,2)
  talk(site);field_idle()
  ck('pending reward retry starts no new SOS battle',not rd(symbols['sSOS'],1))
 ck(site['plate']+' reward delivered exactly once',qty(site['plate'])==1 and qs(index)==3)
 ck(site['plate']+' actor removed after collection',oid(site)>=16)
 ck(site['plate']+' count advances',invoke('LegendsPlates_CountCompleted')==step+1)
 if step+1<len(manifest['lead_order']):ck(site['plate']+' reveals next lead',qs(manifest['lead_order'][step+1])==1)
 else:ck('all receipts request Birch awakening',invoke('LegendsPlates_QuestState',c['LA_QUEST_PLATES'])==2)
 visit(site);ck(site['plate']+' stays hidden after return',oid(site)>=16)
ck('all seventeen guardian receipts completed',invoke('LegendsPlates_CountCompleted')==17)
# The actual Birch event upgrades the item, but the chapter remains open until the audience.
g,n=mapid('LittlerootTown_ProfessorBirchsLab');warp(g,n,6,5)
wr(symbols['gSpecialVar_LastTalked'],1,2)
invoke('ScriptContext_SetupScript',symbols['LegendsPlates_BirchAwakening']);field_idle()
ck('Birch replaces Blank with Legend Plate',qty('Blank')==0 and qty('Legend')==1)
ck('awakening does not skip Arceus audience',invoke('LegendsPlates_QuestState',c['LA_QUEST_PLATES'])==1 and not invoke('FlagGet',c['FLAG_LA_MET_ARCEUS']))
# Walk over the real coordinate event, rather than directly invoking its script.
g,n=mapid('Sinnoh_Spear_Pillar');warp(g,n,15,13);frames(30)
ck('audience enabled after awakening',invoke('VarGet',c['VAR_TEMP_1'])==1)
frames(18,64);frames(20)
arceus_name=rd(symbols['gSpeakerNamesTable']+c['SP_NAME_ARCEUS']*4)
until(lambda:rd(symbols['gSpeakerName'])==arceus_name,press=True);frames(100)
capture('arceus_telepathy')
ck('Arceus appears on the dais',invoke('GetObjectEventIdByLocalIdAndMap',2,n,g)<16)
ck('Arceus is a conversation, not a battle',not rd(symbols['sSOS'],1))
field_idle()
ck('audience recorded separately',invoke('FlagGet',c['FLAG_LA_MET_ARCEUS'])==1)
ck('Arceus disappears',invoke('GetObjectEventIdByLocalIdAndMap',2,n,g)>=16)
ck('Plate chapter complete after audience',invoke('LegendsPlates_QuestState',c['LA_QUEST_PLATES'])==3)
ck('control restored after final scene',invoke('ArePlayerFieldControlsLocked')==0)
capture('after_arceus')
warp(g,n,15,13);frames(18,64);frames(120)
ck('audience does not replay on return',invoke('VarGet',c['VAR_TEMP_1'])==0 and rd(symbols['sGlobalScriptContextStatus'],1)==2)
ck('native save succeeds',invoke('TrySavingData',0)==1)
invoke('FlagClear',c['FLAG_LA_MET_ARCEUS'])
ck('native reload restores completed audience',invoke('LoadGameSave',0)==1 and invoke('FlagGet',c['FLAG_LA_MET_ARCEUS'])==1)
ck('native reload preserves seventeen receipts',invoke('LegendsPlates_CountCompleted')==17)
lib.shutdown()
(D/'validation.json').write_text(json.dumps(dict(checks=checks,user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),'guardian chain checks',flush=True)
