from pathlib import Path
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_pc_integration.py').read_text().split('start(0)')[0], 'helpers', 'exec'))
D=R/'.la_work/raid-interaction-test';D.mkdir(exist_ok=True)
start(0)
invoke('ScriptGiveMon',448,20,0)
warp(0,11,10,13)
frames(8,64);frames(12)
def prompt():
 frames(3,1);frames(12)
 for i in range(3000):
  if active('Task_HandleYesNoInput') is not None:break
  frames(1,1 if i%24<3 else 0)
 else:raise AssertionError('no raid confirmation')
 frames(20)
prompt();capture('confirmation')
frames(3,2);frames(90)
assert not rd(symbols['sTrial'],1)
assert not rd(symbols['sLockFieldControls'],1)
print('PASS: decline preserves field control',flush=True)
prompt();frames(3,1);frames(60)
assert rd(symbols['sTrial'],1)
frames(900)
wr(symbols['gBattleOutcome'],2,1)
for i in range(12000):
 if not rd(symbols['sTrial'],1) and rd(symbols['gMain']+4)==symbols['CB2_Overworld']|1 and not rd(symbols['sLockFieldControls'],1):break
 frames(1,1 if i%24<3 else 0)
else:raise AssertionError('raid script did not release control')
print('PASS: accept starts raid and completion releases field script',flush=True)
capture('back_at_den')
lib.shutdown()
