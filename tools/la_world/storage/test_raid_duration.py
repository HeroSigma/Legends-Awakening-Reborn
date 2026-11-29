from pathlib import Path
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_pc_integration.py').read_text().split('start(0)')[0], 'helpers', 'exec'))
D=R/'.la_work/raid-duration-test';D.mkdir(exist_ok=True)
start(0)
invoke('ScriptGiveMon',448,80,0)
for flag in range(0x867,0x86F):invoke('FlagSet',flag)
invoke('SetMonMoveSlot',symbols['gParties'],150,0)
invoke('LegendsRaid_StartTrial')
for i in range(24000):
 if rd(symbols['gBattleTurnCounter'],1)>=4:break
 # Keep the boss alive to exercise more than the ordinary three-turn limit.
 if rd(symbols['gBattleMons']+140+42,2)>0:
  wr(symbols['gBattleMons']+140+42,rd(symbols['gBattleMons']+140+46,2),2)
 frames(1,1 if i%24<3 else 0)
assert rd(symbols['gBattleTurnCounter'],1)>=4
assert invoke('GetActiveGimmick',1)==4
assert invoke('LegendsRaid_IsTrial')==1
assert invoke('IsStoryBattleCaptureBlocked')==1
print('PASS: boss stays Dynamaxed after four turns; capture blocked; trial active',flush=True)
capture('four_turns')
lib.shutdown()
