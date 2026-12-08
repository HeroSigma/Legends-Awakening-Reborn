"""Native station blockade and upper-summit trainer sight checks."""
from pathlib import Path
import json,hashlib,shutil
R=Path.cwd()
h=(R/'tools/la_world/story/test_blue_chimney.py').read_text().split('start(0);')[0]
h=h.replace('names=[',"names=['FLAG_HIDE_ROUTE_112_TEAM_MAGMA','MAP_ROUTE112','MAP_ROUTE112_CABLE_CAR_STATION','FLAG_HIDE_MT_CHIMNEY_TEAM_MAGMA','FLAG_HIDE_MT_CHIMNEY_TEAM_AQUA','FLAG_HIDE_MT_CHIMNEY_TRAINERS','VAR_LA_CHIMNEY_GAUNTLET','LOCALID_MT_CHIMNEY_MAGMA_GRUNT_1','LOCALID_MT_CHIMNEY_TABITHA',",1)
exec(compile(h,'helpers','exec'))
D=R/'docs/fixes/chimney-access-staging';D.mkdir(parents=True,exist_ok=True)
def capture(n):shutil.copy2(shot('chimney_fix_'+n),D/(n+'.png'))
def setup():
 start(0)
 invoke('FlagSet',c['FLAG_LA_RED_DEX_GIFTS'])
 for i in range(3):invoke('FlagSet',c['FLAG_BADGE01_GET']+i)
 invoke('ScriptGiveMon',260,30,0)
def mapid():
 group,num=location();return group*256+num
setup();invoke('FlagClear',c['FLAG_HIDE_ROUTE_112_TEAM_MAGMA'])
for x in [28,29]:
 at('MAP_ROUTE112',x,28);frames(40,64)
 check('closed station door '+str(x),mapid()==c['MAP_ROUTE112'] and pos()==(x,28))
capture('closed_station')
# An old save already inside cannot board until the same access flag is granted.
at('MAP_ROUTE112_CABLE_CAR_STATION',6,8);frames(1)
invoke('ScriptContext_SetupScript',symbols['Route112_CableCarStation_EventScript_Attendant']);frames(150);capture('boarding_denied');finish('closed_attendant')
check('closed attendant stays inside',mapid()==c['MAP_ROUTE112_CABLE_CAR_STATION'])
invoke('FlagSet',c['FLAG_HIDE_ROUTE_112_TEAM_MAGMA'])
at('MAP_ROUTE112',28,28);frames(40,64);frames(180)
check('authorized station entry',mapid()==c['MAP_ROUTE112_CABLE_CAR_STATION'])
lib.shutdown()
for local,x,y in [('LOCALID_MT_CHIMNEY_MAGMA_GRUNT_1',13,18),('LOCALID_MT_CHIMNEY_TABITHA',12,12)]:
 setup()
 for n in ['FLAG_LA_BLUE_CHIMNEY_BRIEFED','FLAG_LA_BLUE_CABLE_MET','FLAG_LA_BLUE_CHIMNEY_BOARDED']:invoke('FlagSet',c[n])
 for n in ['FLAG_HIDE_MT_CHIMNEY_TEAM_MAGMA','FLAG_HIDE_MT_CHIMNEY_TEAM_AQUA']:invoke('FlagClear',c[n])
 invoke('FlagSet',c['FLAG_HIDE_MT_CHIMNEY_TRAINERS']);invoke('VarSet',c['VAR_LA_CHIMNEY_GAUNTLET'],5)
 at('MAP_MT_CHIMNEY',x,y)
 frames(24,64)
 for i in range(1800):
  frames(1,1 if i%20<2 else 0)
  if rd(symbols['gMain']+4)==symbols['BattleMainCB2']|1:break
 else:capture('failure');raise AssertionError('guard did not engage '+local)
 check('guard starts sight battle '+local,True);capture(local.lower());lib.shutdown()
(D/'validation.json').write_text(json.dumps(dict(checks=checks,user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),'access and sight checks',flush=True)
