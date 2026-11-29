"""Native route entrance, decline, Totem reward script, and return warp."""
from pathlib import Path
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_legends_grottos.py').read_text().split('\nstart(0)\n')[0],'grotto_helpers','exec'))
checks=[]
start(0)
invoke('FlagSet',c['FLAG_RECEIVED_SECRET_POWER'])
g,n=maps['Route111'];warp(g,n,13,20);tap(64);frames(30);tap(1)
until(lambda:active('Task_HandleYesNoInput') is not None,press=True);frames(20);capture('entrance_prompt');tap(1)
until(lambda:location()==maps['SecretBase_Tree1'],press=True);frames(180)
until(lambda:rd(symbols['sGlobalScriptContextStatus'],1)==2,press=True)
check('real_route_entrance',invoke('LegendsGrottos_CurrentSite')==0)
check('grotto_item_actor',invoke('GetObjectEventIdByLocalIdAndMap',1,*reversed(maps['SecretBase_Tree1']))<16)
# Face the item from the entry mat and interact normally.
frames(16,64);frames(30);tap(1)
until(lambda:active('Task_HandleYesNoInput') is not None,press=True);frames(20);tap(128);tap(1);frames(180)
check('decline_keeps_Totem',special('LegendsGrottos_CheckItem')==1 and rd(symbols['sSOS'],1)==0)
for i in range(2):
 invoke('ScriptGiveMon',c['SPECIES_LUGIA'],100,0)
 for slot in range(4):invoke('SetMonMoveSlot',symbols['gParties']+i*100,c['MOVE_SPLASH'],slot)
invoke('ScriptContext_SetupScript',symbols['LegendsGrotto_Item'])
until(lambda:active('Task_HandleYesNoInput') is not None,press=True);frames(20);tap(1)
until(lambda:rd(symbols['gBattleMainFunc'])==symbols['HandleTurnActionSelectionState']|1,press=True)
bm=symbols['gBattleMons']+c['sizeof(struct BattlePokemon)']
wr(bm+c['offsetof(struct BattlePokemon,hp)'],1,2);wr(bm+c['offsetof(struct BattlePokemon,status1)'],c['STATUS1_BURN'])
until(lambda:rd(symbols['sSOS'],1)==0,press=True);frames(180)
until(lambda:rd(symbols['sGlobalScriptContextStatus'],1)==2,press=True);frames(90)
check('field_script_grants_ring',invoke('CountTotalItemQuantityInBag',c['ITEM_Z_POWER_RING'])==1)
check('field_script_grants_crystal',invoke('CountTotalItemQuantityInBag',c['ITEM_NORMALIUM_Z'])==1)
check('field_item_disappears',invoke('GetObjectEventIdByLocalIdAndMap',1,*reversed(maps['SecretBase_Tree1']))>=16)
capture('first_grotto_cleared')
# Player entered on the southern mat. Walk south through the native exit.
frames(90,128);frames(180)
until(lambda:location()==maps['Route111'],press=True)
check('native_exit_returns_to_route',location()==maps['Route111'])
check('exit_preserves_entrance_location',abs(pos()[0]-13)<=1 and abs(pos()[1]-20)<=1)
lib.shutdown()
(D/'field-validation.json').write_text(json.dumps(dict(checks=checks,user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),'grotto field checks',flush=True)
