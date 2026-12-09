"""Hoopa introduction, mountain reunion, understanding milestone and compatibility."""
from pathlib import Path
import json,hashlib,struct,re,shutil
R=Path.cwd()
h=(R/'tools/la_world/story/test_ashes_silph.py').read_text().split('\nsetup(6)')[0]
h=h.replace('names=[',"names=['FLAG_LA_BLUE_CHIMNEY_BOARDED','FLAG_LA_KNOWS_HOOPA','FLAG_LA_UNDERSTANDS_POKEMON','VAR_LA_CHIMNEY_GAUNTLET','LOCALID_ASHES_CHIMNEY_HOOPA','LOCALID_LA_RETURN_WALLY','LOCALID_LA_RETURN_KIRLIA','LOCALID_LA_BLUE_CHIMNEY','LOCALID_LA_CHIMNEY_RED','LOCALID_ASHES_CHIMNEY_MAY','LOCALID_LA_CHIMNEY_PIKACHU','LOCALID_LA_CHIMNEY_CHARIZARD','LOCALID_LA_CHIMNEY_MAY_PARTNER',",1)
exec(compile(h,'helpers','exec'))
D=R/'docs/story/hoopa-mountain-return';D.mkdir(parents=True,exist_ok=True)
def actor(n):return invoke('GetObjectEventIdByLocalIdAndMap',c[n],c['MAP_MT_CHIMNEY']&255,c['MAP_MT_CHIMNEY']>>8)
def ax(n):
 a=symbols['gObjectEvents']+actor(n)*36;return rd(a+16,2)-7,rd(a+18,2)-7
def capture(n):frames(120);shutil.copy2(shot('hoopa_return_'+n),D/(n+'.png'))
def begin_return():
 setup(6);invoke('FlagSet',c['FLAG_DEFEATED_EVIL_TEAM_MT_CHIMNEY']);invoke('FlagSet',c['FLAG_LA_WALLY_RESCUED']);invoke('FlagSet',c['FLAG_LA_KNOWS_HOOPA']);invoke('VarSet',c['VAR_LA_CHIMNEY_GAUNTLET'],5);invoke('VarSet',c['VAR_LA_ASHES_STATE'],5)
 at('MAP_MT_CHIMNEY',10,8)
setup(6)
for n in sorted(symbols):
 if not n.startswith('HoopaStory_Text_'):continue
 data=[]
 for j in range(2400):
  b=rd(symbols[n]+j,1)
  if b==255:break
  data.append(b)
 for i,line in enumerate(re.split(b'[\xfe\xfb\xfa]',bytes(data))):
  if 253 in line:continue
  for j,b in enumerate(line+b'\xff'):wr(0x03007500+j,b,1)
  check('font '+n+' '+str(i),invoke('GetStringWidth',1,0x03007500,0)<=208)
invoke('FlagSet',c['FLAG_DEFEATED_EVIL_TEAM_MT_CHIMNEY']);invoke('FlagSet',c['FLAG_LA_BLUE_CHIMNEY_BOARDED']);invoke('VarSet',c['VAR_LA_CHIMNEY_GAUNTLET'],5)
at('MAP_MT_CHIMNEY',13,7)
addr=0x03007600
for j,b in enumerate(bytes([4])+struct.pack('<I',symbols['LegendsAshes_ChimneyAftermath'])+bytes([0x6c,2])):wr(addr+j,b,1)
invoke('ScriptContext_SetupScript',addr)
waitfor(lambda:textseen('HoopaStory_Text_Dex'),'dex_identification')
check('partner staged clear of Blue',ax('LOCALID_LA_CHIMNEY_MAY_PARTNER')==(15,8) and ax('LOCALID_LA_BLUE_CHIMNEY')!=(15,8));check('Hoopa visible before named introduction',actor('LOCALID_ASHES_CHIMNEY_HOOPA')<16);check('understanding not granted by Dex',not f('FLAG_LA_UNDERSTANDS_POKEMON'));capture('pokedex')
finish('portal_introduction');check('Dex records Hoopa identity',f('FLAG_LA_KNOWS_HOOPA'));check('Dex marks seen only',invoke('GetSetPokedexFlag',invoke('SpeciesToNationalPokedexNum',c['SPECIES_HOOPA']),0)==1 and invoke('GetSetPokedexFlag',invoke('SpeciesToNationalPokedexNum',c['SPECIES_HOOPA']),1)==0);check('no early companion',not f('FLAG_LA_HOOPA_COMPANION'))
lib.shutdown()
begin_return();waitfor(lambda:textseen('HoopaStory_Text_Back'),'mountain_landing')
check('same mountain entry coordinates',pos()==(10,8))
for n in ['LOCALID_LA_BLUE_CHIMNEY','LOCALID_LA_CHIMNEY_RED','LOCALID_ASHES_CHIMNEY_MAY','LOCALID_LA_CHIMNEY_PIKACHU','LOCALID_LA_CHIMNEY_CHARIZARD','LOCALID_LA_CHIMNEY_MAY_PARTNER']:check('waiting gang '+n,actor(n)<16)
check('Wally does not precede the player',actor('LOCALID_LA_RETURN_WALLY')>=16)
waitfor(lambda:textseen('HoopaStory_Text_Seconds'),'seconds_elapsed');capture('seconds')
waitfor(lambda:textseen('HoopaStory_Text_WallyShock'),'wally_emerges')
check('Wally walked clear of ring',ax('LOCALID_LA_RETURN_WALLY')==(9,9));check('Kirlia follows Wally',ax('LOCALID_LA_RETURN_KIRLIA')==(10,9));check('player clears portal lane',pos()==(9,8));capture('reunion')
waitfor(lambda:textseen('HoopaStory_Text_FirstThought'),'first_telepathy')
check('Hoopa approaches player',ax('LOCALID_ASHES_CHIMNEY_HOOPA')==(10,8));check('ability not granted before first exchange',not f('FLAG_LA_UNDERSTANDS_POKEMON'));capture('first_telepathy')
waitfor(lambda:textseen('HoopaStory_Text_OnlyCry'),'private_voice')
waitfor(lambda:textseen('HoopaStory_Text_ReportGiovannis'),'two_giovannis_report');check('understanding established before report',f('FLAG_LA_UNDERSTANDS_POKEMON'));check('companion waits until invitation and report',not f('FLAG_LA_HOOPA_COMPANION'));capture('paradigm_report')
finish('mountain_reunion_done')
check('chapter completes on mountain',v('VAR_LA_ASHES_STATE')==6 and location()==(c['MAP_MT_CHIMNEY']>>8,c['MAP_MT_CHIMNEY']&255));check('low-cap Hoopa remains companion',f('FLAG_LA_HOOPA_COMPANION') and not f('FLAG_LA_HOOPA_JOINED'));check('static Hoopa removed',actor('LOCALID_ASHES_CHIMNEY_HOOPA')>=16);check('Flannery not moved remotely',not f('FLAG_LA_FLANNERY_RETURNED_GYM'))
at('MAP_MT_CHIMNEY',10,8);check('return never replays',ended());check('Wally heads home after leaving scene',actor('LOCALID_LA_RETURN_WALLY')>=16)
invoke('FlagClear',c['FLAG_LA_UNDERSTANDS_POKEMON']);invoke('FlagClear',c['FLAG_LA_KNOWS_HOOPA']);invoke('LegendsAshes_SetGraphics');check('old completed companion save compatible',f('FLAG_LA_UNDERSTANDS_POKEMON') and f('FLAG_LA_KNOWS_HOOPA'))
lib.shutdown()
# A battery saved in the old pending Lavaridge return is redirected, not reset.
setup(1);invoke('FlagSet',c['FLAG_DEFEATED_EVIL_TEAM_MT_CHIMNEY']);invoke('FlagSet',c['FLAG_LA_WALLY_RESCUED']);invoke('VarSet',c['VAR_LA_ASHES_STATE'],5)
at('MAP_LAVARIDGE_TOWN',9,11);waitfor(lambda:location()==(c['MAP_MT_CHIMNEY']>>8,c['MAP_MT_CHIMNEY']&255),'legacy_redirect');check('legacy pending return reaches mountain',v('VAR_LA_ASHES_STATE')==5)
lib.shutdown()
setup(1,7);invoke('ScriptGiveMon',c['SPECIES_HOOPA'],50,0)
for name in ['FLAG_DEFEATED_EVIL_TEAM_MT_CHIMNEY','FLAG_LA_WALLY_RESCUED','FLAG_LA_HOOPA_JOINED','FLAG_LA_HOOPA_COMPANION']:invoke('FlagSet',c[name])
invoke('VarSet',c['VAR_LA_ASHES_STATE'],5);at('MAP_MT_CHIMNEY',10,8);finish('owned_legacy_reunion')
check('old owned Hoopa not duplicated',rd(symbols['gPartiesCount'],1)==2 and f('FLAG_LA_HOOPA_JOINED'))
check('old owned Hoopa not also a companion',not f('FLAG_LA_HOOPA_COMPANION'))
lib.shutdown()
(D/'validation.json').write_text(json.dumps(dict(checks=checks,user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),'Hoopa reunion checks',flush=True)
