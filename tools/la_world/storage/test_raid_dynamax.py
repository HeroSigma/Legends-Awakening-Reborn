from pathlib import Path
import sys,json
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_pc_integration.py').read_text().split('start(0)')[0], 'helpers', 'exec'))
mode=sys.argv[1] if len(sys.argv)>1 else 'player'
D=R/'.la_work'/('raid-v2-'+mode);D.mkdir(exist_ok=True)
checks=[]
def ck(n,v):
 assert v,n
 checks.append(n)
def gimmick(trainer):return rd(rd(symbols['gBattleStruct'])+768+11+trainer*6,1)
def until(fn,limit=18000,press=False):
 for i in range(limit):
  if fn():return
  frames(1,1 if press and i%24<3 else 0)
 capture('timeout');state('raid-v2-timeout')
 print('mainfunc',hex(rd(symbols['gBattleMainFunc'])),'controllers',[hex(rd(symbols['gBattlerControllerFuncs']+i*4)) for i in range(4)],'exec',hex(rd(symbols['gBattleControllerExecFlags'])),'script',hex(rd(symbols['gBattlescriptCurrInstr'])),flush=True)
 raise AssertionError('timed out '+mode)
start(0)
species=invoke('GetFormSpeciesId',80,2)
invoke('ScriptGiveMon',species,26,0)
for flag in range(0x867,0x86F):invoke('FlagSet',flag)
for slot in range(4):invoke('SetMonMoveSlot',symbols['gParties'],93,slot)
playerHP=invoke('GetMonData3',symbols['gParties'],65,0)
invoke('LegendsRaid_StartTrial')
bossBaseHP=invoke('GetMonData3',symbols['gParties']+600,65,0)
until(lambda:rd(symbols['gBattleMainFunc'])==symbols['HandleTurnActionSelectionState']|1,press=True)
frames(30)
ck('boss Dynamax active',gimmick(1)==4)
ck('player initially normal',gimmick(0)==0)
ck('Red initially normal',gimmick(2)==0)
ck('boss HP six times normal',rd(symbols['gBattleMons']+140+46,2)==bossBaseHP*6)
ck('player HP not scaled by boss intro',rd(symbols['gBattleMons']+46,2)==playerHP)
ck('player can Dynamax without partner reserving it',invoke('CanDynamax',0)==1)
ck('Red cannot claim energy before player confirms',invoke('CanDynamax',2)==0)
capture('boss_intro')
frames(3,1);frames(20)
until(lambda:rd(symbols['gBattleControllerExecFlags']) & 1 and rd(symbols['gBattlerControllerFuncs']) != symbols['PlayerBufferRunCommand']|1)
frames(25)
if mode=='player':
 frames(3,8);frames(20)
 ck('Dynamax selectable in real move menu',rd(rd(symbols['gBattleStruct'])+768+4,1)==1)
 capture('player_selects_dynamax')
frames(3,1);frames(20)
until(lambda:gimmick(0 if mode=='player' else 2)==4,press=True)
ck('chosen team member Dynamaxes',gimmick(0 if mode=='player' else 2)==4)
ck('other teammate stays normal',gimmick(2 if mode=='player' else 0)==0)
frames(240)
capture('team_transformation')
print('PASS',mode,len(checks),checks,flush=True)
(D/'checks.json').write_text(json.dumps(checks,indent=2))
lib.shutdown()
