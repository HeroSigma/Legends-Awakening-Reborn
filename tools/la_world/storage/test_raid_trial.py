from pathlib import Path
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_pc_integration.py').read_text().split('start(0)')[0], 'helpers', 'exec'))
D=R/'.la_work/raid-trial-test';D.mkdir(exist_ok=True)
start(0)
invoke('ScriptGiveMon',448,20,0)
for flag in range(0x867,0x86F):invoke('FlagSet',flag)
snapshot=bytes(rd(symbols['gParties']+i,1) for i in range(600))
invoke('LegendsRaid_StartTrial')
print('started',invoke('LegendsRaid_IsTrial'),flush=True)
assert invoke('LegendsRaid_IsTrial')==1
for i in range(900):frames(1,1 if i%24<3 else 0)
capture('battle')
print('battlers',rd(symbols['gBattlersCount'],1),'absent',rd(symbols['gAbsentBattlerFlags'],1),'outcome',rd(symbols['gBattleOutcome'],1),flush=True)
print('species',[rd(symbols['gBattleMons']+i*140,2) for i in range(4)],flush=True)

print('turns',rd(symbols['gBattleTurnCounter'],4),flush=True)
wr(symbols['gBattleMons']+140+42,1,2)
# Let real move selection and damage finish the encounter.
for i in range(20000):
 if not rd(symbols['sTrial'],1):break
 frames(1,1 if i%24<3 else 0)
print('finished',not rd(symbols['sTrial'],1),'outcome',rd(symbols['gBattleOutcome'],1),'frames',i,flush=True)
capture('returned')
assert not rd(symbols['sTrial'],1)
frames(240)
restored=bytes(rd(symbols['gParties']+i,1) for i in range(600))
print('party byte differences',[i for i,(a,b) in enumerate(zip(snapshot,restored)) if a!=b],flush=True)
assert snapshot==restored
capture('field_return')
lib.shutdown()
