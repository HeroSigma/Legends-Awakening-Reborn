"""Native climate forecasts, map transitions, story overrides and battle weather."""
from pathlib import Path
import json,struct,subprocess,tempfile,hashlib,shutil
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_pc_integration.py').read_text().split('start(0)')[0],'helpers','exec'))
D=R/'docs/features/regional-weather';D.mkdir(parents=True,exist_ok=True)
names=['WEATHER_NONE','WEATHER_SUNNY','WEATHER_SUNNY_CLOUDS','WEATHER_SHADE','WEATHER_RAIN','WEATHER_RAIN_THUNDERSTORM','WEATHER_SNOW','WEATHER_SANDSTORM','WEATHER_VOLCANIC_ASH','WEATHER_FOG_HORIZONTAL','WEATHER_DROUGHT','offsetof(struct SaveBlock1,dailySeed)','offsetof(struct Time,days)','offsetof(struct Time,hours)','offsetof(struct Time,minutes)']
with tempfile.TemporaryDirectory() as td:
 td=Path(td);(td/'c.c').write_text('#include "global.h"\n#include "field_weather.h"\n#include "rtc.h"\nconst unsigned v[]={'+','.join(names)+'};')
 subprocess.run(['arm-none-eabi-gcc','-iquote','include','-mabi=apcs-gnu','-mthumb','-march=armv4t','-DMODERN=1','-DEMERALD','-std=gnu17','-c',str(td/'c.c'),'-o',str(td/'c.o')],check=True)
 subprocess.run(['arm-none-eabi-objcopy','-O','binary','--only-section=.rodata',str(td/'c.o'),str(td/'c.bin')],check=True)
 c=dict(zip(names,struct.unpack('<'+str(len(names))+'I',(td/'c.bin').read_bytes())))
checks=[]
def check(n,v):checks.append(dict(test=n,passed=bool(v)));assert v,n
def capture(n):shutil.copy2(shot('climate_'+n),D/(n+'.png'))
mg=json.loads((R/'data/maps/map_groups.json').read_text())
def go(name,x=10,y=10):
 for group,gn in enumerate(mg['group_order']):
  if name in mg[gn]:warp(group,mg[gn].index(name),x,y);return
 raise AssertionError(name)
def slot():
 invoke('RtcCalcLocalTime');p=symbols['gLocalTime']
 return rd(p+c['offsetof(struct Time,days)'],2)*48+rd(p+c['offsetof(struct Time,hours)'],1)*2+rd(p+c['offsetof(struct Time,minutes)'],1)//30
start(0)
allowed=[
 ['SUNNY','SUNNY_CLOUDS','RAIN','RAIN_THUNDERSTORM'],
 ['SUNNY','SUNNY_CLOUDS','RAIN','RAIN_THUNDERSTORM'],
 ['SHADE','FOG_HORIZONTAL','RAIN'],['SUNNY','SHADE','SNOW'],['SUNNY','VOLCANIC_ASH']]
for climate,weather in enumerate(allowed):
 values={invoke('LegendsWeather_Forecast',1,climate,t,12345) for t in range(256)}
 check('climate_'+str(climate)+'_only_sensible_conditions',values=={c['WEATHER_'+x] for x in weather})
check('forecasts_repeat_without_RNG_reroll',len({invoke('LegendsWeather_Forecast',1,0,99,12345) for i in range(30)})==1)
go('Route102',10,10)
s=slot()
seed=next(v for v in range(500) if invoke('LegendsWeather_Forecast',1,0,s,v)==c['WEATHER_RAIN'])
wr(rd(symbols['gSaveBlock1Ptr'])+c['offsetof(struct SaveBlock1,dailySeed)'],seed)
invoke('SetSavedWeatherFromCurrMapHeader');invoke('DoCurrentWeather');frames(420)
check('eligible_route_gets_forecast_rain',invoke('GetSavedWeather')==c['WEATHER_RAIN'] and invoke('GetCurrentWeather')==c['WEATHER_RAIN'])
capture('route_rain')
forecast=invoke('GetSavedWeather')
go('OldaleTown',5,9);frames(240)
check('neighboring_town_shares_front',invoke('GetSavedWeather')==forecast)
go('LittlerootTown_ProfessorBirchsLab',6,5);frames(180)
check('indoors_stays_dry',invoke('GetSavedWeather')==c['WEATHER_NONE'])
go('Route102',10,10);frames(240)
check('entering_building_does_not_reroll_forecast',invoke('GetSavedWeather')==forecast)
invoke('SetWeather',c['WEATHER_DROUGHT']);frames(420)
for i in range(300):invoke('LegendsWeather_Tick')
check('explicit_script_weather_is_not_overwritten',invoke('GetSavedWeather')==c['WEATHER_DROUGHT'])
invoke('SetSavedWeatherFromCurrMapHeader');invoke('DoCurrentWeather');frames(420)
# Force an expired forecast slot; the normal idle weather task must resolve it.
wr(symbols['sClimate'],0)
for i in range(270):invoke('LegendsWeather_Tick')
check('idle_tick_refreshes_forecast_slot',rd(symbols['sClimate'])==slot())
wr(symbols['sClimate'],0)
invoke('LockPlayerFieldControls')
for i in range(270):invoke('LegendsWeather_Tick')
check('forecast_waits_during_locked_scene',rd(symbols['sClimate'])==0)
invoke('UnlockPlayerFieldControls')
check('changed_map_header_weather_takes_priority',invoke('LegendsWeather_ResolveMap',c['WEATHER_SNOW'])==c['WEATHER_SNOW'])
check('native_story_header_preserves_special_weather',invoke('LegendsWeather_ResolveMap',c['WEATHER_SANDSTORM'])==c['WEATHER_SANDSTORM'])
go('PetalburgWoods',17,20);frames(300)
check('forest_never_gets_snow_sand_or_drought',invoke('GetSavedWeather') in [c['WEATHER_SHADE'],c['WEATHER_FOG_HORIZONTAL'],c['WEATHER_RAIN']])
capture('forest')
# Exercise actual native effects, not only the forecast pool.
s=slot()
fogSeed=next(v for v in range(500) if invoke('LegendsWeather_Forecast',1,2,s,v)==c['WEATHER_FOG_HORIZONTAL'])
wr(rd(symbols['gSaveBlock1Ptr'])+c['offsetof(struct SaveBlock1,dailySeed)'],fogSeed)
invoke('SetSavedWeatherFromCurrMapHeader');invoke('DoCurrentWeather');frames(600)
check('forest_fog_effect_finishes_transition',invoke('GetCurrentWeather')==c['WEATHER_FOG_HORIZONTAL'])
capture('forest_fog')
go('Sinnoh_Snowpoint_City',10,10)
s=slot()
snowSeed=next(v for v in range(500) if invoke('LegendsWeather_Forecast',5,3,s,v)==c['WEATHER_SNOW'])
wr(rd(symbols['gSaveBlock1Ptr'])+c['offsetof(struct SaveBlock1,dailySeed)'],snowSeed)
invoke('SetSavedWeatherFromCurrMapHeader');invoke('DoCurrentWeather');frames(600)
check('cold_area_snow_effect_finishes_transition',invoke('GetCurrentWeather')==c['WEATHER_SNOW'])
capture('cold_snow')
go('Route111',13,13)
check('desert_route_keeps_its_authored_weather_zones',rd(symbols['sClimate']+9,1)==0)
# Existing rain-to-battle bridge must still see the live weather.
go('Route102',10,10)
invoke('SetWeather',c['WEATHER_RAIN']);frames(420)
invoke('ScriptGiveMon',25,30,0);invoke('CreateRandomMon',symbols['gParties']+600,265,10)
invoke('BattleSetup_StartScriptedWildBattle')
for i in range(10000):
 if rd(symbols['gBattleMainFunc'])==symbols['HandleTurnActionSelectionState']|1:break
 frames(1,1 if i%20==0 else 0)
else:raise AssertionError('battle startup')
check('rain_is_inherited_by_battle',rd(symbols['gBattleWeather'],2)!=0)
capture('rain_battle')
lib.shutdown()
(D/'validation.json').write_text(json.dumps(dict(checks=checks,user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),'regional weather checks',flush=True)
