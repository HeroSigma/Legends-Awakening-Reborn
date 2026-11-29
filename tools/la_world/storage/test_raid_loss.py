from pathlib import Path
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_pc_integration.py').read_text().split('start(0)')[0], 'helpers', 'exec'))
D=R/'.la_work/raid-loss-test';D.mkdir(exist_ok=True)
start(0)
invoke('ScriptGiveMon',263,2,0)
snapshot=bytes(rd(symbols['gParties']+i,1) for i in range(600))
money=invoke('GetMoney',rd(symbols['gSaveBlock1Ptr'])+0x490)
partner=rd(symbols['gPartnerTrainerId'],2)
invoke('LegendsRaid_StartTrial')
# Force a simple attack selection for a reproducible natural defeat test.
for slot in range(4):invoke('SetMonMoveSlot',symbols['gParties']+600,317,slot)
for i in range(30000):
 if not rd(symbols['sTrial'],1):break
 frames(1,1 if i%24<3 else 0)
print('natural outcome',rd(symbols['gBattleOutcome'],1),'frames',i,flush=True)
assert rd(symbols['gBattleOutcome'],1)==2
assert not rd(symbols['sTrial'],1)
frames(300)
assert snapshot==bytes(rd(symbols['gParties']+i,1) for i in range(600))
assert partner==rd(symbols['gPartnerTrainerId'],2)
assert money==invoke('GetMoney',rd(symbols['gSaveBlock1Ptr'])+0x490)
assert not invoke('LegendsSOS_IsActive')
assert not invoke('IsStoryBattleCaptureBlocked')
print('PASS: defeat return, party, partner, money and SOS isolation',flush=True)
capture('loss_return')
lib.shutdown()
