from pathlib import Path
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_pc_integration.py').read_text().split('start(0)')[0], 'helpers', 'exec'))
D=R/'.la_work/quest-pressure-test';D.mkdir(exist_ok=True)
start(0)
invoke('ScriptGiveMon',972,20,0)
invoke('PreferredFollower_Set',0)
invoke('VarSet',0x40dc,1);invoke('VarSet',0x40db,0);invoke('FlagSet',0x28)
invoke('FlagSet',0x907)
warp(89,14,7,42);frames(90)
invoke('LoadMessageBoxAndBorderGfx')
# Compare the frame region that the full-screen quest image overwrites.
framebytes=bytes(rd(0x06000000+0x214*32+i,1) for i in range(15*32))
invoke('LockPlayerFieldControls');invoke('FreezeObjectEvents')
fillers=[]
for i in range(64):
 sprite=invoke('CreateSpriteUnchecked',symbols['gDummySpriteTemplate'],0,0,0)
 if sprite==64:break
 fillers.append(sprite);wr(symbols['gSprites']+sprite*68+62,rd(symbols['gSprites']+sprite*68+62,1)|4,1)
invoke('LegendsQuests_Open');tid=active('Task_Quests');assert tid is not None
base=symbols['gTasks']+tid*40+8
wr(base+2,46,2);wr(base+6,1,2)
for i in range(40):invoke('DrawQuest',tid)
assert rd(base+4,2)==64
assert invoke('LegendsQuest_State',46)==1
capture('full_slots_legend_plate')
frames(3,2);frames(12);frames(3,2);frames(30)
assert active('Task_Quests') is None
assert not rd(symbols['sLockFieldControls'],1)
assert framebytes==bytes(rd(0x06000000+0x214*32+i,1) for i in range(15*32))
for sprite in fillers:invoke('DestroySprite',symbols['gSprites']+sprite*68)
print('PASS: full sprite slots, 40 Legend Plate redraws, close, controls and dialogue graphics',flush=True)
# A normal preview still appears after pressure is removed.
invoke('LegendsQuests_Open');tid=active('Task_Quests');base=symbols['gTasks']+tid*40+8
wr(base+2,46,2);wr(base+6,1,2);invoke('DrawQuest',tid)
assert rd(base+4,2)<64
frames(3);capture('normal_legend_plate')
frames(3,2);frames(12);frames(3,2);frames(30)
print('PASS: giver preview returns when space is available',flush=True)
lib.shutdown()
