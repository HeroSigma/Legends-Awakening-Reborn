"""Native grotto receipts, entrances, daily resets and all reused interiors. Isolated battery."""
from pathlib import Path
import tempfile,subprocess,struct,json,hashlib,shutil
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_pc_integration.py').read_text().split('start(0)')[0],'helpers','exec'))
D=R/'docs/features/hidden-grottos';D.mkdir(parents=True,exist_ok=True)
sites=json.loads((R/'data/legends_grottos.json').read_text())
names=['FLAG_RECEIVED_SECRET_POWER','FLAG_SYS_GAME_CLEAR','VAR_LA_GROTTO_CURRENT','VAR_LA_GROTTO_WON_0','VAR_LA_GROTTO_CLAIM_0','VAR_LA_GROTTO_DAILY_0','ITEM_Z_POWER_RING','ITEM_ELECTRIUM_Z','ITEM_MANECTITE','FLAG_BADGE03_GET','FLAG_TEMP_12','B_OUTCOME_WON','B_OUTCOME_RAN','B_OUTCOME_LOST','SPECIES_LUGIA','MOVE_SPLASH','sizeof(struct BattlePokemon)','offsetof(struct BattlePokemon,hp)','offsetof(struct BattlePokemon,status1)','STATUS1_BURN','ITEM_NORMALIUM_Z']+[s['base'] for s in sites]+[s['item'] for s in sites[:35]]
with tempfile.TemporaryDirectory() as td:
 td=Path(td);(td/'c.c').write_text('#include "global.h"\n#include "battle.h"\n#include "constants/vars.h"\n#include "constants/flags.h"\n#include "constants/secret_bases.h"\n#include "constants/moves.h"\nconst unsigned v[]={'+','.join(names)+'};')
 subprocess.run(['arm-none-eabi-gcc','-iquote','include','-mabi=apcs-gnu','-mthumb','-march=armv4t','-DMODERN=1','-DEMERALD','-std=gnu17','-c',str(td/'c.c'),'-o',str(td/'c.o')],check=True)
 subprocess.run(['arm-none-eabi-objcopy','-O','binary','--only-section=.rodata',str(td/'c.o'),str(td/'c.bin')],check=True)
 c=dict(zip(names,struct.unpack('<'+str(len(names))+'I',(td/'c.bin').read_bytes())))
checks=[]
def check(n,v):
 checks.append(dict(test=n,passed=bool(v)))
 assert v,n
 print(n,flush=True)
def special(name,a=None):
 if a is not None:wr(symbols['gSpecialVar_0x8004'],a,2)
 invoke(name);return rd(symbols['gSpecialVar_Result'],2)
def until(p,limit=14000,press=False):
 for i in range(limit):
  if p():return
  frames(1,1 if press and i%20==0 else 0)
 shutil.copy2(shot('grotto_failure'),D/'failure.png')
 print('DEBUG', {k:hex(rd(symbols[k])) for k in ['gBattleMainFunc','gBattlescriptCurrInstr','gBattleControllerExecFlags','gBattleOutcome']}, 'hp', [rd(symbols['gBattleMons']+b*c['sizeof(struct BattlePokemon)']+c['offsetof(struct BattlePokemon,hp)'],2) for b in range(4)], flush=True)
 raise AssertionError(('timeout',hex(rd(symbols['gMain']+4))))
def capture(n):shutil.copy2(shot('grotto_'+n),D/(n+'.png'))
mg=json.loads((R/'data/maps/map_groups.json').read_text());maps={}
for g,gn in enumerate(mg['group_order']):
 for n,name in enumerate(mg[gn]):maps[name]=(g,n)
base_names=['RedCave','BrownCave','BlueCave','YellowCave','Tree','Shrub']
def interior(base):return 'SecretBase_'+base_names[base//40]+str((base//10)%4+1)
def visit(i):
 b=c[sites[i]['base']];name=interior(b);g,n=maps[name]
 d=json.loads((R/'data/maps'/name/'map.json').read_text());o=d['object_events'][0]
 invoke('VarSet',c['VAR_LA_GROTTO_CURRENT'],b)
 warp(g,n,o['x'],o['y']+1)
 return d,o
start(0)
check('75_unique_entrances',len(set(s['base'] for s in sites))==75)
check('35_unique_crystals',len(set(s['item'] for s in sites[:35]))==35)
check('closed_before_TM',special('LegendsGrottos_CheckEntrance',c[sites[0]['base']])==0)
check('Z_shop_locked_before_TM',invoke('LegendsStore_ItemAllowed',c['ITEM_ELECTRIUM_Z'])==0)
invoke('FlagSet',c['FLAG_RECEIVED_SECRET_POWER'])
check('Z_shop_unlocks_with_TM',invoke('LegendsStore_ItemAllowed',c['ITEM_ELECTRIUM_Z'])==1)
check('Mega_shop_still_badge_gated',invoke('LegendsStore_ItemAllowed',c['ITEM_MANECTITE'])==0)
visited=set()
for i,s in enumerate(sites):
 if i<35 or interior(c[s['base']]) not in visited:
  d,o=visit(i);visited.add(interior(c[s['base']]))
  check('identity_'+str(i),invoke('LegendsGrottos_CurrentSite')==i)
  check('actor_'+str(i),invoke('GetObjectEventIdByLocalIdAndMap',1,*reversed(maps[interior(c[s['base']])] ))<16)
  check('floor_'+str(i),invoke('MapGridGetCollisionAt',o['x']+7,o['y']+7)==0)
  check('approach_'+str(i),invoke('MapGridGetCollisionAt',o['x']+7,o['y']+8)==0)
  check('state_'+str(i),special('LegendsGrottos_CheckItem')==(4 if s['league'] else 1 if i<35 else 3))
check('24_existing_interiors',len(visited)==24)
visit(0);capture('normalium_before')
check('unwon_crystal_cannot_be_taken',special('LegendsGrottos_Claim')==0)
check('unwon_ring_cannot_be_taken',special('LegendsGrottos_ClaimRing')==0)
check('two_ready_partners_required',special('LegendsGrottos_StartBattle')==2)
for i in range(2):
 invoke('ScriptGiveMon',c['SPECIES_LUGIA'],100,0)
 for slot in range(4):invoke('SetMonMoveSlot',symbols['gParties']+i*100,c['MOVE_SPLASH'],slot)
# Exercise the native scripted battle and its real result callback.
check('battle_started',special('LegendsGrottos_StartBattle')==1)
until(lambda:rd(symbols['gBattleMainFunc'])==symbols['HandleTurnActionSelectionState']|1,press=True)
check('real_totem_session',invoke('LegendsSOS_IsGuardian')==1)
check('Totem_capture_blocked',invoke('IsStoryBattleCaptureBlocked')==1) if 'IsStoryBattleCaptureBlocked' in symbols else None
capture('totem_intro')
# Let a full turn resolve: a guaranteed helper must arrive.
for b in range(2):
 tap(1);frames(30);tap(1);frames(60)
until(lambda:rd(symbols['gBattleTurnCounter'],2)>=1,press=True)
until(lambda:rd(symbols['sSOS']+3,1)>=1,press=True)
check('SOS_helper_arrives',rd(symbols['sSOS']+3,1)==1)
capture('totem_sos')
until(lambda:rd(symbols['gBattleMons']+3*c['sizeof(struct BattlePokemon)']+c['offsetof(struct BattlePokemon,hp)'],2)>0,press=True)
until(lambda:rd(symbols['gBattleMainFunc'])==symbols['HandleTurnActionSelectionState']|1,press=True)
capture('totem_sos')
# Resolve helpers before the guardian, as in the existing SOS regression.
def burn(b):
 m=symbols['gBattleMons']+b*c['sizeof(struct BattlePokemon)']
 wr(m+c['offsetof(struct BattlePokemon,hp)'],1,2)
 wr(m+c['offsetof(struct BattlePokemon,status1)'],c['STATUS1_BURN'])
burn(3)
until(lambda:rd(symbols['gBattlerPartyIndexes']+6,2)==2 and rd(symbols['gBattleMons']+3*c['sizeof(struct BattlePokemon)']+c['offsetof(struct BattlePokemon,hp)'],2)>0,press=True)
until(lambda:rd(symbols['gBattleMainFunc'])==symbols['HandleTurnActionSelectionState']|1,press=True)
burn(3)
until(lambda:rd(symbols['gBattleMons']+3*c['sizeof(struct BattlePokemon)']+c['offsetof(struct BattlePokemon,hp)'],2)==0,press=True)
until(lambda:rd(symbols['gBattleMainFunc'])==symbols['HandleTurnActionSelectionState']|1,press=True)
burn(1)
until(lambda:rd(symbols['sSOS'],1)==0,press=True)
frames(180)
until(lambda:rd(symbols['sGlobalScriptContextStatus'],1)==2,press=True)
check('victory_leaves_reward_pending',special('LegendsGrottos_CheckItem')==2)
check('first_win_ring',special('LegendsGrottos_ClaimRing')==1 and invoke('CountTotalItemQuantityInBag',c['ITEM_Z_POWER_RING'])==1)
check('ring_not_duplicated',special('LegendsGrottos_ClaimRing')==0)
check('crystal_award',special('LegendsGrottos_Claim')==1 and invoke('CountTotalItemQuantityInBag',c['ITEM_NORMALIUM_Z'])==1)
check('same_day_no_supply',special('LegendsGrottos_CheckItem')==0)
invoke('DoDailyEvents',1)
check('next_day_supplies',special('LegendsGrottos_CheckItem')==3)
check('daily_award',special('LegendsGrottos_Claim')==1)
check('daily_only_once',special('LegendsGrottos_Claim')==0)
# Every other crystal receipt uses independent bits, including the 16/32 boundaries.
invoke('FlagSet',c['FLAG_SYS_GAME_CLEAR'])
for i in range(1,35):
 visit(i);invoke('LegendsGrottos_GuardianWon',i)
 check('pending_'+str(i),special('LegendsGrottos_CheckItem')==2)
 check('claim_'+str(i),special('LegendsGrottos_Claim')==1)
 check('owned_'+str(i),invoke('CountTotalItemQuantityInBag',c[sites[i]['item']])==1)
visit(0);check('first_receipt_preserved',special('LegendsGrottos_CheckItem')==0)
invoke('LegendsGrottos_ResetDaily')
for i in range(75):
 visit(i);check('daily_site_'+str(i),special('LegendsGrottos_CheckItem')==3)
 check('daily_claim_'+str(i),special('LegendsGrottos_Claim')==1)
 check('daily_empty_'+str(i),special('LegendsGrottos_CheckItem')==0)
check('save',invoke('TrySavingData',0)==1)
check('reload',invoke('LoadGameSave',0)==1)
visit(0);check('receipts_survive_save',special('LegendsGrottos_CheckItem')==0)
lib.shutdown()
(D/'validation.json').write_text(json.dumps(dict(checks=checks,user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),'grotto checks',flush=True)
