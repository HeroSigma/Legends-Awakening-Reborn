from pathlib import Path
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_pc_integration.py').read_text().split('start(0)')[0], 'helpers', 'exec'))
D=R/'.la_work/quest-vram-test';D.mkdir(exist_ok=True)
start(0);invoke('FlagSet',0x907)
invoke('LockPlayerFieldControls');invoke('FreezeObjectEvents')
bitmap=symbols['sSpriteTileAllocBitmap'];saved=bytes(rd(bitmap+i,1) for i in range(128))
pals=invoke('CountFreePaletteSlots')
allocated=0
for i in range(1024):
 if invoke('AllocSpriteTiles',1)&0xffff==0xffff:break
 allocated+=1
invoke('LegendsQuests_Open');tid=active('Task_Quests');assert tid is not None
base=symbols['gTasks']+tid*40+8;wr(base+2,46,2);wr(base+6,1,2)
for i in range(40):invoke('DrawQuest',tid)
assert rd(base+4,2)==64
assert invoke('CountFreePaletteSlots')==pals
frames(3);capture('no_graphics_space')
frames(3,2);frames(12);frames(3,2);frames(30)
assert active('Task_Quests') is None
assert not rd(symbols['sLockFieldControls'],1)
for i,v in enumerate(saved):wr(bitmap+i,v,1)
print('PASS: graphics exhaustion, 40 redraws, no palette leak and clean close; filled tiles',allocated,flush=True)
lib.shutdown()
