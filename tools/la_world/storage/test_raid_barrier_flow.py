from pathlib import Path
# Reuse the integration setup, ending at the first command menu.
s=Path('tools/la_world/storage/test_raid_dynamax.py').read_text().split("capture('boss_intro')")[0]
s=s.replace("mode=sys.argv[1] if len(sys.argv)>1 else 'player'","mode='flow'").replace("species,26,0","species,60,0")
exec(compile(s,'setup','exec'))
snapshot=bytes(rd(symbols['gParties']+i,1) for i in range(600))
frames(3,1);frames(30)
frames(3,8);frames(20)
ck('player selected Dynamax for full battle',rd(rd(symbols['gBattleStruct'])+768+4,1)==1)
frames(3,1);frames(20)
phases=0;shield=False
for i in range(40000):
 if not rd(symbols['sTrial'],1):break
 current=rd(symbols['sPhases'],1)
 shield|=rd(symbols['sShields'],1)>0
 if current>phases:
  phases=current;frames(90);capture('phase_'+str(phases))
 frames(1,1 if i%24<3 else 0)
else:
 capture('flow_timeout');state('raid-flow-timeout');raise AssertionError('raid battle did not finish')
frames(300)
ck('both shield phases occurred in actual combat',phases==2 and shield)
ck('victory through normal battle resolution',rd(symbols['gBattleOutcome'],1)==1)
ck('original party restored exactly',snapshot==bytes(rd(symbols['gParties']+i,1) for i in range(600)))
capture('victory_return')
print('PASS full raid flow',len(checks),checks,flush=True)
lib.shutdown()
