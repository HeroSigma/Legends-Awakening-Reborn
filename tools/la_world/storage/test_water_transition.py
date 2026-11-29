from pathlib import Path
import json
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_pc_integration.py').read_text().split('start(0)')[0], 'helpers', 'exec'))
D=R/'.la_work/water-test';D.mkdir(exist_ok=True)
start(0)
av=symbols['gPlayerAvatar'];obj=symbols['gObjectEvents']+rd(av+5,1)*36
x=rd(obj+16,2);y=rd(obj+18,2)
oldflags=rd(av,1)
results=[]
def ck(name,v):
 assert v,name
 results.append(name)
# Behavior guard must work even when the target is a passable land tile.
for mode in [1,2,4]:
 wr(av,mode,1)
 for behavior in [0x10,0x11,0x12,0x14,0x15]:
  got=invoke('CheckForObjectEventCollision',obj,x,y,1,behavior)
  ck('no surf mode %d behavior %d'%(mode,behavior),got!=0)
# Surf and Dive retain the native collision result on the same target.
for mode in [8,16]:
 wr(av,mode,1)
 baseline=invoke('CheckForObjectEventCollision',obj,x,y,1,0)
 ck('water traversal mode %d preserves collision'%mode,invoke('CheckForObjectEventCollision',obj,x,y,1,0x10)==baseline)
# Bridges, shallow water and puddles are not treated as deep water.
wr(av,1,1)
baseline=invoke('CheckForObjectEventCollision',obj,x,y,1,0)
for behavior in [0x16,0x17,0x70,0x71,0x78]:
 ck('walkable behavior %d preserved'%behavior,invoke('CheckForObjectEventCollision',obj,x,y,1,behavior)==baseline)
wr(av,oldflags,1)
# Saturated optional trail: exercise the real field effect lifecycle.
old=[rd(symbols['gSprites']+i*68+62,1) for i in range(64)]
for i,v in enumerate(old):wr(symbols['gSprites']+i*68+62,v|1,1)
# Use native list insertion, then the effect function, without running sprites.
# FLDEFF_POKEBALL_TRAIL is extracted from the header enum below.
import re
s=(R/'include/constants/field_effects.h').read_text()
m=re.search(r'#define FLDEFF_POKEBALL_TRAIL\s+(0x[0-9A-Fa-f]+|[0-9]+)',s)
effect=int(m.group(1),0)
ck('saturated trail returns safely',invoke('FieldEffectStart',effect)==0)
ck('failed trail removes its active entry',invoke('FieldEffectActiveListContains',effect)==0)
for i,v in enumerate(old):wr(symbols['gSprites']+i*68+62,v,1)
lib.shutdown()
(R/'docs/fixes/water-collision/native-checks.json').write_text(json.dumps(dict(passed=True,checks=results),indent=2)+'\n')
print('PASSED',len(results),flush=True)
