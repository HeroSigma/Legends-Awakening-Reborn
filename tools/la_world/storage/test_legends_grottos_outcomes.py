"""Grotto flee/loss retries leave rewards unearned."""
from pathlib import Path
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_legends_grottos.py').read_text().split('\nstart(0)\n')[0],'grotto_helpers','exec'))
checks=[]
for outcome in ['run','loss']:
 start(0);invoke('FlagSet',c['FLAG_RECEIVED_SECRET_POWER']);visit(0)
 for i in range(2):
  invoke('ScriptGiveMon',c['SPECIES_LUGIA'],100,0)
  for slot in range(4):invoke('SetMonMoveSlot',symbols['gParties']+i*100,c['MOVE_SPLASH'],slot)
 check(outcome+'_started',special('LegendsGrottos_StartBattle')==1)
 until(lambda:rd(symbols['gBattleMainFunc'])==symbols['HandleTurnActionSelectionState']|1,press=True)
 if outcome=='run':check('escape',invoke('TryRunFromBattle',0)==1)
 else:
  for b in [0,2]:
   m=symbols['gBattleMons']+b*c['sizeof(struct BattlePokemon)']
   wr(m+c['offsetof(struct BattlePokemon,hp)'],1,2);wr(m+c['offsetof(struct BattlePokemon,status1)'],c['STATUS1_BURN'])
 until(lambda:rd(symbols['sSOS'],1)==0,press=True);frames(180)
 visit(0)
 check(outcome+'_retry_available',special('LegendsGrottos_CheckItem')==1)
 check(outcome+'_no_ring',invoke('CountTotalItemQuantityInBag',c['ITEM_Z_POWER_RING'])==0)
 check(outcome+'_no_crystal',invoke('CountTotalItemQuantityInBag',c['ITEM_NORMALIUM_Z'])==0)
 check(outcome+'_no_capture_leak',invoke('IsStoryBattleCaptureBlocked')==0)
 lib.shutdown()
(D/'outcomes-validation.json').write_text(json.dumps(dict(checks=checks,user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),'grotto outcome checks',flush=True)
