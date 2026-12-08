"""Native arrival staging, failed call, Rocket battle, alarm and retry behavior."""
from pathlib import Path
import json,hashlib,shutil
R=Path.cwd()
h=(R/'tools/la_world/story/test_ashes_silph.py').read_text().split('\nsetup(6)')[0]
h=h.replace('names=[',"names=['FLAG_LA_PAST_SAFFRON_ARRIVED','LOCALID_LA_PAST_CITY_5',",1)
exec(compile(h,'helpers','exec'))
D=R/'docs/story/silph-arrival';D.mkdir(parents=True,exist_ok=True)
def capture(n):
 frames(120)
 shutil.copy2(shot('silph_arrival_'+n),D/(n+'.png'))
def guardpos():
 i=invoke('GetObjectEventIdByLocalIdAndMap',c['LOCALID_LA_PAST_CITY_5'],c['MAP_KANTOAR_3_10_SAFFRONCITY']&255,c['MAP_KANTOAR_3_10_SAFFRONCITY']>>8)
 return rd(symbols['gObjectEvents']+i*36+16,2)-7,rd(symbols['gObjectEvents']+i*36+18,2)-7
setup(6);invoke('VarSet',c['VAR_LA_ASHES_STATE'],4)
for n in sorted(symbols):
 if not (n.startswith('Ashes_Text_') or n=='LegendsPastSaffron_EntranceGuardAlerted_Text'):continue
 data=[]
 for j in range(2400):
  b=rd(symbols[n]+j,1)
  if b==255:break
  data.append(b)
 for i,line in enumerate(re.split(b'[\xfe\xfb\xfa]',bytes(data))):
  if 253 in line:continue
  for j,b in enumerate(line+b'\xff'):wr(0x03007500+j,b,1)
  check('line fit '+n+' '+str(i),invoke('GetStringWidth',1,0x03007500,0)<=208)
at('MAP_KANTOAR_3_10_SAFFRONCITY',33,32)
waitfor(lambda:textseen('Ashes_Text_WhereAreWe'),'look_around');check('looks around at landing',pos()==(33,32));capture('landing')
waitfor(lambda:textseen('LegendsPastSaffron_Sign_4_Text'),'read_sign');check('walks to real left sign',pos()==(29,32));capture('sign')
waitfor(lambda:textseen('Ashes_Text_SilphKanto'),'recognition');check('recognizes Silph after jump',pos()==(29,32));capture('recognition')
waitfor(lambda:textseen('Ashes_Text_TryCallingMay'),'attempt_call');check('call before confrontation',guardpos()==(34,31))
waitfor(lambda:textseen('Ashes_Text_CallFailed'),'failed_call');check('arrival not completed before battle',not f('FLAG_LA_PAST_SAFFRON_ARRIVED'));capture('failed_call')
waitfor(lambda:textseen('Ashes_Text_EntranceGuard'),'guard_approach');check('guard beside player',guardpos()==(30,32));capture('confrontation')
waitfor(ready,'entrance_battle');check('entrance uses Rocket profile',v('VAR_LA_SILPH_OPPONENT')==1);check('no completion from entering battle',not f('FLAG_LA_PAST_SAFFRON_ARRIVED'))
win();waitfor(lambda:textseen('Ashes_Text_EntranceGuardAlarm'),'guard_alarm');check('alarm follows victory',f('FLAG_LA_PAST_SAFFRON_ARRIVED'));capture('alarm')
finish('arrival_end');check('guard clears path after radio',guardpos()==(34,31));check('player remains at sign',pos()==(29,32))
at('MAP_KANTOAR_3_10_SAFFRONCITY',33,32);check('completed arrivals do not replay',ended() and pos()==(33,32))
lib.shutdown()
# A loss uses normal blackout and cannot record a defeated guard/alarm.
setup(6);invoke('VarSet',c['VAR_LA_ASHES_STATE'],4)
at('MAP_KANTOAR_3_10_SAFFRONCITY',33,32);waitfor(ready,'retry_battle')
wr(symbols['gBattleOutcome'],2,1);wr(symbols['gBattleMainFunc'],symbols['HandleEndTurn_BattleLost']|1)
finish('blackout');check('loss keeps arrival pending',not f('FLAG_LA_PAST_SAFFRON_ARRIVED'))
at('MAP_KANTOAR_3_10_SAFFRONCITY',33,32);waitfor(lambda:textseen('Ashes_Text_WhereAreWe'),'retry_arrival');check('arrival can retry after loss',not f('FLAG_LA_PAST_SAFFRON_ARRIVED'))
lib.shutdown()
(D/'validation.json').write_text(json.dumps(dict(checks=checks,user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),'Silph arrival checks',flush=True)
