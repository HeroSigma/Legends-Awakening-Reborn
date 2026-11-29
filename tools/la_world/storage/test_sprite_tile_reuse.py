from pathlib import Path
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_pc_integration.py').read_text().split('start(0)')[0], 'helpers', 'exec'))
D=R/'.la_work/sprite-reuse';D.mkdir(exist_ok=True)
start(0)
flagaddr=symbols['sShouldProcessSpriteCopyRequests']
# A queued grass/frame upload targets tiles which have since been released.
invoke('AllocSpriteTiles',0)
tile=invoke('AllocSpriteTiles',1)
addr=0x06010000+tile*32
invoke('AllocSpriteTiles',0)
wr(flagaddr,0,1)
for i in range(32):wr(0x03007400+i,0x11,1)
invoke('RequestSpriteCopy',0x03007400,addr,32)
# Keep an unrelated upload queued to prove cancellation is range-specific.
for i in range(32):wr(0x03007500+i,0x22,1)
invoke('RequestSpriteCopy',0x03007500,addr+64,32)
again=invoke('AllocSpriteTiles',1)
assert again==tile
for i in range(0,32,2):wr(addr+i,0x7777,2)
wr(flagaddr,1,1)
invoke('ProcessSpriteCopyRequests')
values=[rd(addr+i,1) for i in range(32)]
assert all(v==0x77 for v in values),values
assert all(rd(addr+64+i,1)==0x22 for i in range(32))
print('PASS: reused tiles preserved; unrelated copy processed',flush=True)
# A missing compressed sheet must not create an active corrupted sprite.
for i in range(24):wr(0x03007600+i,rd(symbols['gDummySpriteTemplate']+i,1),1)
wr(0x03007600,0xBC01,2)
assert invoke('CreateSpriteUnchecked',0x03007600,0,0,0)==64
print('PASS: missing sheet rejected',flush=True)
lib.shutdown()
