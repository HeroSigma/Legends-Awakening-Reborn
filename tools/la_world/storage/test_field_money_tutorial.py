"""Native field money UI and guided custom Start menu; isolated saves."""
from pathlib import Path
import tempfile,struct,json,hashlib,shutil
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_pc_integration.py').read_text().split('start(0)')[0],'helpers','exec'))
D=R/'docs/features/field-panel-fixes';D.mkdir(parents=True,exist_ok=True)
names=['POKENAV_MODE_FORCE_CALL_EXIT','offsetof(struct SaveBlock1,flags)','offsetof(struct SaveBlock1,money)','VAR_SLATEPORT_MUSEUM_1F_STATE','VAR_RUSTBORO_CITY_STATE','FLAG_SYS_POKENAV_GET','FLAG_SYS_POKEMON_GET','FLAG_SYS_POKEDEX_GET','FLAG_HAS_MATCH_CALL','FLAG_ENABLE_MR_STONE_POKENAV','FLAG_ADDED_MATCH_CALL_TO_POKENAV','WINDOW_WIDTH','WINDOW_HEIGHT','STD_WINDOW_BASE_TILE_NUM','MULTI_B_PRESSED']
with tempfile.TemporaryDirectory() as td:
 td=Path(td);(td/'c.c').write_text('#include "global.h"\n#include "pokenav.h"\n#include "window.h"\n#include "menu.h"\n#include "constants/flags.h"\n#include "constants/vars.h"\n#include "constants/script_menu.h"\nconst unsigned v[]={'+','.join(names)+'};')
 subprocess.run(['arm-none-eabi-gcc','-iquote','include','-mabi=apcs-gnu','-mthumb','-march=armv4t','-DMODERN=1','-DEMERALD','-std=gnu17','-c',str(td/'c.c'),'-o',str(td/'c.o')],check=True)
 subprocess.run(['arm-none-eabi-objcopy','-O','binary','--only-section=.rodata',str(td/'c.o'),str(td/'c.bin')],check=True)
 c=dict(zip(names,struct.unpack('<'+str(len(names))+'I',(td/'c.bin').read_bytes())))
checks=[]
def check(n,v):checks.append(dict(test=n,passed=bool(v)));assert v,n;print(n,flush=True)
def until(p,limit=14000,press=False):
 for i in range(limit):
  if p():return
  frames(1,1 if press and i%24<3 else 0)
 capture('failure');raise AssertionError('timeout')
def ended():return rd(symbols['sGlobalScriptContextStatus'],1)==2 and rd(symbols['sLockFieldControls'],1)==0
def capture(n):shutil.copy2(shot('field_panel_'+n),D/(n+'.png'))
mg=json.loads((R/'data/maps/map_groups.json').read_text());maps={}
for g,gn in enumerate(mg['group_order']):
 for n,name in enumerate(mg[gn]):maps[name]=(g,n)
start(0)
g,n=maps['SlateportCity_OceanicMuseum_1F'];warp(g,n,9,9)
mp=rd(symbols['gSaveBlock1Ptr'])+c['offsetof(struct SaveBlock1,money)']
for amount in [0,50,283391,999999999]:
 invoke('DrawMoneyBox',amount,0,0);frames(30)
 wid=rd(symbols['sMoneyBoxWindowId'],1)
 check('window_size_'+str(amount),invoke('GetWindowAttribute',wid,c['WINDOW_WIDTH'])==11 and invoke('GetWindowAttribute',wid,c['WINDOW_HEIGHT'])==4)
 capture('money_'+str(amount));invoke('ChangeAmountInMoneyBox',0);frames(10)
 invoke('HideMoneyBox');frames(10);check('money_window_closed_'+str(amount),rd(symbols['sMoneyBoxActive'],1)==0)
invoke('SetMoney',mp,283391)
invoke('ScriptContext_SetupScript',symbols['SlateportCity_OceanicMuseum_1F_EventScript_PayEntranceFee'])
until(lambda:active('Task_HandleYesNoInput') is not None,press=True);frames(30);capture('museum_prompt')
frames(3,2);frames(15);until(ended,press=True)
check('decline_keeps_money',invoke('GetMoney',mp)==283391)
check('decline_cleans_panel',rd(symbols['sMoneyBoxActive'],1)==0)
invoke('ScriptContext_SetupScript',symbols['SlateportCity_OceanicMuseum_1F_EventScript_PayEntranceFee'])
until(lambda:active('Task_HandleYesNoInput') is not None,press=True);frames(30);tap(1)
until(lambda:invoke('GetMoney',mp)==283341,press=True);frames(80);capture('museum_paid')
until(ended,press=True)
check('entry_fee_once',invoke('GetMoney',mp)==283341 and invoke('VarGet',c['VAR_SLATEPORT_MUSEUM_1F_STATE'])==1)
check('paid_cleans_panel',rd(symbols['sMoneyBoxActive'],1)==0)
lib.shutdown()
for theme in range(4):
 start(0);invoke('CustomStartMenu_SetTheme',theme)
 invoke('ScriptMenu_CreateStartMenuForPokenavTutorial');frames(60)
 tid=active('Task_HandlePokenavTutorialInput')
 check('custom_tutorial_'+str(theme),tid is not None and rd(symbols['sCustomMenu'])!=0)
 for i in range(3):frames(3,128);frames(15)
 check('Pokenav_row_'+str(theme),rd(symbols['gTasks']+tid*40+8,2)==3)
 capture('tutorial_theme_'+str(theme));tap(1);frames(30)
 check('Pokenav_legacy_result_'+str(theme),rd(symbols['gSpecialVar_Result'],2)==3)
 check('tutorial_resources_released_'+str(theme),rd(symbols['sCustomMenu'])==0 and active('Task_HandlePokenavTutorialInput') is None)
 # Repeated openings and cancellation must release the same resources.
 for repeat in range(3):
  invoke('ScriptMenu_CreateStartMenuForPokenavTutorial');frames(40);frames(3,2);frames(20)
  check('cancel_'+str((theme,repeat)),rd(symbols['gSpecialVar_Result'],2)==c['MULTI_B_PRESSED'] and rd(symbols['sCustomMenu'])==0)
 lib.shutdown()
# Exercise the real script's retry and correct-choice transition into PokéNav.
start(0)
for name in ['FLAG_SYS_POKENAV_GET','FLAG_SYS_POKEMON_GET','FLAG_SYS_POKEDEX_GET','FLAG_HAS_MATCH_CALL','FLAG_ENABLE_MR_STONE_POKENAV']:
 invoke('FlagSet',c[name])
g,n=maps['RustboroCity'];warp(g,n,20,15)
invoke('LockPlayerFieldControls')
invoke('ScriptContext_SetupScript',symbols['RustboroCity_EventScript_MatchCallTutorial'])
until(lambda:active('Task_HandlePokenavTutorialInput') is not None);frames(20)
frames(3,2);frames(20)
until(lambda:active('Task_HandlePokenavTutorialInput') is not None,press=True);frames(20)
check('cancel_retries_without_unlocking',invoke('ArePlayerFieldControlsLocked')!=0)
# Select a wrong item, then use the corrected retry menu.
tap(1);frames(30);until(lambda:active('Task_HandlePokenavTutorialInput') is not None,press=True);frames(20)
for i in range(3):frames(3,128);frames(15)
tap(1)
until(lambda:rd(symbols['gMain']+4)==symbols['CB2_Pokenav']|1,press=True)
check('real_tutorial_opens_Pokenav',rd(symbols['sCustomMenu'])==0 and invoke('FlagGet',c['FLAG_ADDED_MATCH_CALL_TO_POKENAV'])==1)
frames(180);capture('pokenav_tutorial_open')
for i in range(2):frames(3,128);frames(18)
tap(1)
until(lambda:rd(rd(symbols['gPokenavResources'])+8,2)==c['POKENAV_MODE_FORCE_CALL_EXIT'],press=True)
check('mandatory_Stone_call_made',invoke('GetPokenavMode')==c['POKENAV_MODE_FORCE_CALL_EXIT'])
for i in range(900):frames(1,1 if i%24<3 else 0)
for i in range(6000):
 if rd(symbols['gMain']+4)==symbols['CB2_Overworld']|1:break
 frames(1,2 if i%24<3 else 0)
else:raise AssertionError('Pokenav tutorial did not return to field')
until(ended,press=True)
check('tutorial_finishes_story_state',invoke('VarGet',c['VAR_RUSTBORO_CITY_STATE'])==7)
check('tutorial_restores_field_controls',invoke('ArePlayerFieldControlsLocked')==0)
capture('stone_tutorial_completed')
tap(8);frames(60)
check('normal_Start_menu_reopens',rd(symbols['sCustomMenu'])!=0)
capture('normal_menu_after_tutorial');frames(3,2);frames(30)
check('normal_menu_closes',rd(symbols['sCustomMenu'])==0 and invoke('ArePlayerFieldControlsLocked')==0)
lib.shutdown()
(D/'validation.json').write_text(json.dumps(dict(checks=checks,user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),'field panel checks',flush=True)
