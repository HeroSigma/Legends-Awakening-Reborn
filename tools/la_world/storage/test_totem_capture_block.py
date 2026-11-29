"""Ball menu and forced Master/Strange Ball scripts cannot capture Totems."""
from pathlib import Path
R=Path.cwd()
src=(R/'tools/la_world/storage/test_legends_grottos.py').read_text().split('\nstart(0)\n')[0]
extra=['SPECIES_GUMSHOOS_TOTEM','SPECIES_MAGIKARP','ITEM_MASTER_BALL','ITEM_STRANGE_BALL','B_OUTCOME_CAUGHT','MON_DATA_SPECIES']
src=src.replace('names=[','names='+repr(extra)+'+[',1)
exec(compile(src,'totem_helpers','exec'))
D=R/'docs/features/hidden-grottos/repairs';D.mkdir(exist_ok=True);checks=[]
for kind in ['grotto','Totem_form']:
 start(0);invoke('FlagSet',c['FLAG_BADGE03_GET'])
 for i in range(2):
  invoke('ScriptGiveMon',c['SPECIES_LUGIA'],100,0)
  for j in range(4):invoke('SetMonMoveSlot',symbols['gParties']+i*100,c['MOVE_SPLASH'],j)
 if kind=='grotto':
  invoke('FlagSet',c['FLAG_RECEIVED_SECRET_POWER']);visit(0);assert special('LegendsGrottos_StartBattle')==1
 else:
  invoke('CreateRandomMon',symbols['gParties']+600,c['SPECIES_GUMSHOOS_TOTEM'],40)
  invoke('BattleSetup_StartScriptedWildBattle')
 until(lambda:rd(symbols['gBattleMainFunc'])==symbols['HandleTurnActionSelectionState']|1,press=True)
 check(kind+'_capture_policy',invoke('IsStoryBattleCaptureBlocked')==1)
 check(kind+'_Ball_menu_blocked',invoke('CanThrowBall')==0)
 for ball in ['ITEM_MASTER_BALL','ITEM_STRANGE_BALL']:
  invoke('AddBagItem',c[ball],1)
  wr(symbols['gLastUsedItem'],c[ball],2);wr(symbols['gBattlerAttacker'],0,1);wr(symbols['gBattlerTarget'],1,1)
  cb1=rd(symbols['gMain']);wr(symbols['gMain'],0)
  invoke('BattleScriptExecute',symbols['BattleScript_BallThrow']);wr(symbols['gMain'],cb1)
  frames(180)
  until(lambda:rd(symbols['gBattleMainFunc'])==symbols['HandleTurnActionSelectionState']|1,press=True)
  check(kind+'_'+ball+'_not_caught',rd(symbols['gBattleOutcome'],1)!=c['B_OUTCOME_CAUGHT'] and rd(symbols['gPartiesCount'],1)==2)
  check(kind+'_'+ball+'_still_blocked',invoke('CanThrowBall')==0)
 capture(kind+'_no_capture')
 lib.shutdown()
# Ordinary encounters still permit a Ball.
start(0);invoke('ScriptGiveMon',c['SPECIES_LUGIA'],100,0)
invoke('CreateRandomMon',symbols['gParties']+600,c['SPECIES_MAGIKARP'],5);invoke('BattleSetup_StartScriptedWildBattle')
until(lambda:rd(symbols['gBattleMainFunc'])==symbols['HandleTurnActionSelectionState']|1,press=True)
check('ordinary_wild_still_catchable',invoke('CanThrowBall')==1)
lib.shutdown()
(D/'capture-validation.json').write_text(json.dumps(dict(checks=checks,user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),'Totem capture checks',flush=True)
