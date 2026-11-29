"""Native route entrance, decline, Totem reward script, and return warp."""
from pathlib import Path
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_legends_grottos.py').read_text().split('\nstart(0)\n')[0],'grotto_helpers','exec'))
import collections,struct
layout_by_name={l['name'].removesuffix('_Layout'):l for l in json.loads((R/'data/layouts/layouts.json').read_text())['layouts']}
def walk_to(target):
 l=layout_by_name['SecretBase_Tree1'];a=(R/l['blockdata_filepath']).read_bytes();tiles=struct.unpack('<'+'H'*(len(a)//2),a);w=l['width']
 floor={(i%w,i//w) for i,v in enumerate(tiles) if v&1023 in [0x20a,0x204]}
 prev={pos():None};q=collections.deque([pos()])
 while q:
  a=q.popleft()
  if a==target:break
  for b in [(a[0]-1,a[1]),(a[0]+1,a[1]),(a[0],a[1]-1),(a[0],a[1]+1)]:
   if b in floor and b not in prev:prev[b]=a;q.append(b)
 assert target in prev
 path=[];at=target
 while prev[at] is not None:path.append(at);at=prev[at]
 for at in reversed(path):
  now=pos();key=16 if at[0]>now[0] else 32 if at[0]<now[0] else 128 if at[1]>now[1] else 64
  move(key,1)
def approach_item():
 o=json.loads((R/'data/maps/SecretBase_Tree1/map.json').read_text())['object_events'][0]
 walk_to((o['x'],o['y']+1));tap(64);frames(20);tap(1)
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
approach_item()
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
d=json.loads((R/'data/maps/SecretBase_Tree1/map.json').read_text());w=d['warp_events'][0]
walk_to((w['x'],w['y']));move(128,1);frames(180)
until(lambda:location()==maps['Route111'],press=True)
check('native_exit_returns_to_route',location()==maps['Route111'])
check('exit_preserves_entrance_location',abs(pos()[0]-13)<=1 and abs(pos()[1]-20)<=1)
lib.shutdown()
(D/'field-validation.json').write_text(json.dumps(dict(checks=checks,user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),'grotto field checks',flush=True)
