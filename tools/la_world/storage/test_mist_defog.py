"""Native mist coverage, unobscured dialogue, Defog and forecast ownership."""
from pathlib import Path
from PIL import Image
R=Path.cwd()
s=(R/'tools/la_world/storage/test_regional_weather.py').read_text().split('checks=[]')[0]
extra=['WEATHER_FOG_DIAGONAL','WEATHER_UNDERWATER_BUBBLES','NUM_FOG_HORIZONTAL_SPRITES','NUM_FOG_DIAGONAL_SPRITES','offsetof(struct Weather,sprites.s2.fogHSprites)','offsetof(struct Weather,sprites.s2.fogDSprites)','offsetof(struct Weather,fogHSpritesCreated)','offsetof(struct Weather,fogDSpritesCreated)','offsetof(struct Weather,fogHScrollCounter)','GFXTAG_FOG_H','GFXTAG_FOG_D','MOVE_DEFOG','MOVE_SPLASH','FIELD_MOVE_DEFOG','PARTY_SIZE']
s=s.replace('names=[','names='+repr(extra)+'+[').replace('#include "rtc.h"',r'#include "rtc.h"\n#include "constants/moves.h"\n#include "field_move.h"')
s=s.replace("D=R/'docs/features/regional-weather'","D=R/'docs/fixes/mist-defog'")
exec(compile(s,'helpers','exec'))
checks=[]
def ck(n,v):checks.append(dict(test=n,passed=bool(v)));assert v,n
def capture(n):
 out=D/(n+'.png');shutil.copy2(shot('mist_'+n),out);return out
def until(fn,limit=8000,press=False):
 for i in range(limit):
  if fn():return
  frames(1,1 if press and i%20<2 else 0)
 capture('failure');raise AssertionError('mist/Defog timeout')
mg=json.loads((R/'data/maps/map_groups.json').read_text())
def go(name,x,y):
 for g,gn in enumerate(mg['group_order']):
  if name in mg[gn]:warp(g,mg[gn].index(name),x,y);return
 raise KeyError(name)
def ptrs(axis):
 count=c['NUM_FOG_'+('HORIZONTAL' if axis=='H' else 'DIAGONAL')+'_SPRITES']
 off=c['offsetof(struct Weather,sprites.s2.fog'+axis+'Sprites)']
 return [rd(symbols['gWeather']+off+i*4) for i in range(count) if rd(symbols['gWeather']+off+i*4)]
def priority(p):return rd(p+4,2)>>10&3
def set_priority(value):
 for p in ptrs('H'):wr(p+4,(rd(p+4,2)&~0xC00)|(value<<10),2)
 wr(symbols['gWeather']+c['offsetof(struct Weather,fogHScrollCounter)'],0,2)
 frames(1)
def diff(a,b,rect):
 aa=Image.open(a).convert('RGB');bb=Image.open(b).convert('RGB')
 return sum(aa.getpixel((x,y))!=bb.getpixel((x,y)) for y in range(rect[1],rect[3]) for x in range(rect[0],rect[2]))
def defog(axis):
 ck(axis+' Defog accepted in mist',invoke('SetUpFieldMove_Defog')==1)
 # The real field script runs below; do not leave a synthetic menu callback pending.
 wr(symbols['gFieldCallback2'],0);wr(symbols['gPostMenuFieldCallback'],0)
 wr(symbols['gSpecialVar_Result'],0,2)
 invoke('ScriptContext_SetupScript',symbols['EventScript_UseDefog'])
 frames(1)
 until(lambda:rd(symbols['sGlobalScriptContextStatus'],1)==2,press=True);frames(600)
 ck(axis+' Defog clears current and saved weather',invoke('GetCurrentWeather')==c['WEATHER_NONE'] and invoke('GetSavedWeather')==c['WEATHER_NONE'])
 ck(axis+' fog sprites removed',not rd(symbols['gWeather']+c['offsetof(struct Weather,fog'+axis+'SpritesCreated)'],1))
 ck(axis+' fog tiles released',invoke('GetSpriteTileStartByTag',c['GFXTAG_FOG_'+axis])==65535)
 ck(axis+' Defog restores player controls',invoke('ArePlayerFieldControlsLocked')==0)
 capture('cleared_'+axis)
start(0)
go('PetalburgWoods',17,20)
slot=invoke('LegendsWeather_GetSlot')
seed=next(v for v in range(500) if invoke('LegendsWeather_Forecast',1,2,slot,v)==c['WEATHER_FOG_HORIZONTAL'])
wr(rd(symbols['gSaveBlock1Ptr'])+c['offsetof(struct SaveBlock1,dailySeed)'],seed)
invoke('SetSavedWeatherFromCurrMapHeader');invoke('DoCurrentWeather');frames(600)
ck('natural forest forecast produces mist',invoke('GetCurrentWeather')==c['WEATHER_FOG_HORIZONTAL'])
ck('mist covers foreground but stays behind dialogue',all(priority(p)<=invoke('GetGpuReg',10)&3 and priority(p)>invoke('GetGpuReg',8)&3 for p in ptrs('H')))
# Recreate the legacy layer in RAM, then compare the same stationary tree canopy.
set_priority(2);before=capture('legacy_layering')
set_priority(1);after=capture('covered_trees')
ck('mist actually reaches formerly uncovered canopy pixels',diff(before,after,(145,29,162,43))>20)
invoke('ScriptContext_SetupScript',symbols['PetalburgWoods_EventScript_Sign2']);frames(300)
set_priority(1);a=capture('dialogue_clear')
set_priority(2);b=capture('dialogue_reference')
ck('dialogue pixels unaffected by foreground mist',diff(a,b,(20,122,200,145))==0)
set_priority(1)
until(lambda:rd(symbols['sGlobalScriptContextStatus'],1)==2,press=True)
invoke('ScriptGiveMon',581,50,0)
for move_slot in range(4):invoke('SetMonMoveSlot',symbols['gParties'],c['MOVE_SPLASH'],move_slot)
ck('Defog requires a Pokemon knowing the move',invoke('FieldMove_FindUser',c['FIELD_MOVE_DEFOG'])==c['PARTY_SIZE'])
invoke('SetMonMoveSlot',symbols['gParties'],c['MOVE_DEFOG'],0)
ck('Pokemon with Defog is found for the party command',invoke('FieldMove_FindUser',c['FIELD_MOVE_DEFOG'])==0)
defog('H')
# An expired regional forecast must not immediately undo explicit field-move clearing.
wr(symbols['sClimate'],0)
for i in range(300):invoke('LegendsWeather_Tick')
frames(600)
ck('cleared forecast mist does not immediately return',invoke('GetCurrentWeather')==c['WEATHER_NONE'] and invoke('GetSavedWeather')==c['WEATHER_NONE'])
ck('Defog rejected after the mist is gone',invoke('SetUpFieldMove_Defog')==0)
go('OldaleTown',5,9);go('PetalburgWoods',17,20);frames(600)
ck('new map visit resumes normal forest weather policy',invoke('GetCurrentWeather') in [c['WEATHER_SHADE'],c['WEATHER_FOG_HORIZONTAL'],c['WEATHER_RAIN']])
invoke('SetWeather',c['WEATHER_FOG_DIAGONAL']);frames(600)
ck('diagonal mist also covers foregrounds',len(ptrs('D'))==c['NUM_FOG_DIAGONAL_SPRITES'] and all(priority(p)==1 for p in ptrs('D')))
capture('diagonal_mist');defog('D')
go('OldaleTown',5,9)
invoke('SetWeather',c['WEATHER_UNDERWATER_BUBBLES']);frames(600)
ck('shared underwater haze retains original depth',len(ptrs('H'))==c['NUM_FOG_HORIZONTAL_SPRITES'] and all(priority(p)==2 for p in ptrs('H')))
ck('Defog does not clear underwater effects',invoke('SetUpFieldMove_Defog')==0)
invoke('SetWeather',c['WEATHER_RAIN']);frames(600)
ck('Defog does not clear rain',invoke('SetUpFieldMove_Defog')==0)
lib.shutdown()
(D/'validation.json').write_text(json.dumps(dict(checks=checks,user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),'mist and Defog checks',flush=True)
