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
partner_fainted=False
bar_counts=set()
for i in range(40000):
 if not rd(symbols['sTrial'],1):break
 current=rd(symbols['sPhases'],1)
 segments=rd(symbols['sShields'],1)
 if segments not in bar_counts:
  frames(4)
  segments=rd(symbols['sShields'],1)
  if segments==rd(symbols['sHudValue'],2):
   window=symbols['gWindows']+rd(symbols['sHud'],1)*12
   pixels=rd(window+8)
   actual=[]
   for x in [1,22,43]:
    value=rd(pixels+(x//8)*32+4+(x%8)//2,1)
    actual.append((value>>(4*(x%2)))&15)
   ck('shield bar pixels match '+str(segments)+' remaining segments',actual==[1 if j<segments else 15 for j in range(3)])
   bar_counts.add(segments)
   capture('bar_'+str(segments))
 shield|=rd(symbols['sShields'],1)>0
 if rd(symbols['gBattleMons']+2*140+42,2)==0 and rd(symbols['gBattleMons']+42,2)>0:
  partner_fainted=True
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
print('partner fainted while player alive:',partner_fainted,flush=True)
print('PASS full raid flow',len(checks),checks,flush=True)
lib.shutdown()
