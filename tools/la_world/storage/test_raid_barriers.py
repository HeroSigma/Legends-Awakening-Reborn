from pathlib import Path
exec(compile((Path.cwd()/'tools/la_world/storage/test_raid_dynamax.py').read_text().split("capture('boss_intro')")[0], 'intro', 'exec'))
# Freeze the battle callback while exercising native combat helpers in isolation.
oldcb=rd(symbols['gMain']);wr(symbols['gMain'],0)
boss=symbols['gBattleMons']+140
maximum=rd(boss+46,2);threshold=maximum*2//3
ck('huge hit stops at first threshold',invoke('LegendsRaid_AdjustDamage',0,1,93,100000)==maximum-threshold)
wr(boss+42,threshold,2)
invoke('LegendsRaid_AfterHit',0,1,93,maximum)
ck('three initial shield segments',rd(symbols['sShields'],1)==3)
ck('ninety percent reduction',invoke('LegendsRaid_AdjustDamage',0,1,93,100)==10)
ck('target status move blocked',invoke('LegendsRaid_BlockStatus',0,1,86)==1)
ck('self status move allowed',invoke('LegendsRaid_BlockStatus',0,0,182)==0)
ck('damaging secondary effect blocked',invoke('LegendsRaid_BlockSecondary',1)==1)
# First shield phase shockwave clears boss status/drops and ally stat stages.
wr(boss+80,0) if False else None
# Deliver the pending wave through its native script scheduler.
wr(symbols['gBattleControllerExecFlags'],0)
ck('barrier announcement scheduled',invoke('LegendsRaid_TryMessage')==1)
wr(symbols['gCurrentTurnActionNumber'],1,1);wr(boss+42,threshold-1,2)
invoke('LegendsRaid_AfterHit',0,1,93,threshold)
ck('normal hit breaks one segment',rd(symbols['sShields'],1)==2)
maxmove=invoke('GetMaxMove',0,93)
ck('test move is a Max Move',invoke('IsMaxMove',maxmove)==1)
wr(symbols['gCurrentTurnActionNumber'],2,1);wr(boss+42,threshold-2,2)
invoke('LegendsRaid_AfterHit',0,1,maxmove,threshold-1)
ck('Max Move breaks two segments',rd(symbols['sShields'],1)==0)
# Second threshold and hits that leave a shielded boss on one HP.
wr(boss+42,maximum//3,2);invoke('LegendsRaid_AfterChip')
ck('second shield phase starts',rd(symbols['sPhases'],1)==2 and rd(symbols['sShields'],1)==3)
wr(boss+42,1,2)
ck('shield prevents KO while segments remain',invoke('LegendsRaid_AdjustDamage',0,1,93,100000)==0)
wr(symbols['gCurrentTurnActionNumber'],3,1)
invoke('LegendsRaid_AfterHit',0,1,maxmove,1)
ck('shield can still break at one HP',rd(symbols['sShields'],1)==1)
wr(symbols['gCurrentTurnActionNumber'],0,1);wr(symbols['gBattleTurnCounter'],1,1)
invoke('LegendsRaid_AfterHit',0,1,93,1)
ck('final segment breaks at one HP',rd(symbols['sShields'],1)==0)
ck('boss becomes defeatable after both phases',invoke('LegendsRaid_AdjustDamage',0,1,93,100)==100)
wr(symbols['sTrial'],0,1)
ck('ordinary battles unaffected by damage rule',invoke('LegendsRaid_AdjustDamage',0,1,93,100)==100)
ck('ordinary status moves unaffected',invoke('LegendsRaid_BlockStatus',0,1,86)==0)
print('PASS barriers',len(checks),checks,flush=True)
lib.shutdown()
