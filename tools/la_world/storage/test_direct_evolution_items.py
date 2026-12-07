"""Native direct-use evolution item eligibility matrix; isolated emulator save."""
from pathlib import Path
import json,struct,subprocess,tempfile,hashlib
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_pc_integration.py').read_text().split('start(0)')[0],'helpers','exec'))
D=R/'docs/fixes/direct-evolution-items';D.mkdir(parents=True,exist_ok=True)
cases=[('PORYGON','UPGRADE','PORYGON2'),('PORYGON2','DUBIOUS_DISC','PORYGON_Z'),('ELECTABUZZ','ELECTIRIZER','ELECTIVIRE'),('MAGMAR','MAGMARIZER','MAGMORTAR'),('RHYDON','PROTECTOR','RHYPERIOR'),('DUSCLOPS','REAPER_CLOTH','DUSKNOIR'),('SEADRA','DRAGON_SCALE','KINGDRA'),('FEEBAS','PRISM_SCALE','MILOTIC'),('SPRITZEE','SACHET','AROMATISSE'),('SWIRLIX','WHIPPED_DREAM','SLURPUFF'),('ONIX','METAL_COAT','STEELIX'),('SCYTHER','METAL_COAT','SCIZOR'),('POLIWHIRL','KINGS_ROCK','POLITOED'),('SLOWPOKE','KINGS_ROCK','SLOWKING')]
names=['ITEM_USE_PARTY_MENU','EVO_MODE_ITEM_CHECK','EVO_MODE_ITEM_USE','CHECK_EVO','SPECIES_NONE','MON_DATA_SPECIES','MON_DATA_HELD_ITEM','ITEM_EVERSTONE']
for a,b,z in cases:names+=['SPECIES_'+a,'ITEM_'+b,'SPECIES_'+z]
names=list(dict.fromkeys(names))
with tempfile.TemporaryDirectory() as td:
 td=Path(td);(td/'c.c').write_text('#include "global.h"\n#include "item.h"\n#include "pokemon.h"\nconst unsigned v[]={'+','.join(names)+'};')
 subprocess.run(['arm-none-eabi-gcc','-iquote','include','-mabi=apcs-gnu','-mthumb','-march=armv4t','-DMODERN=1','-DEMERALD','-std=gnu17','-c',str(td/'c.c'),'-o',str(td/'c.o')],check=True)
 subprocess.run(['arm-none-eabi-objcopy','-O','binary','--only-section=.rodata',str(td/'c.o'),str(td/'c.bin')],check=True)
 c=dict(zip(names,struct.unpack('<'+str(len(names))+'I',(td/'c.bin').read_bytes())))
checks=[]
def ck(n,v):checks.append(dict(test=n,passed=bool(v)));assert v,n
start(0)
invoke('ScriptGiveMon',c['SPECIES_PORYGON'],20,0)
mon=symbols['gParties'];value=0x03007600
for a,b,z in cases:
 item=c['ITEM_'+b];wr(value,c['SPECIES_'+a]);invoke('SetMonData',mon,c['MON_DATA_SPECIES'],value)
 ck(b+' Bag opens party selection',invoke('GetItemType',item)==c['ITEM_USE_PARTY_MENU'])
 ck(b+' evolution handler',invoke('GetItemFieldFunc',item)==symbols['ItemUseOutOfBattle_EvolutionStone']|1)
 for mode in ['EVO_MODE_ITEM_CHECK','EVO_MODE_ITEM_USE']:
  ck(a+' '+mode,invoke('GetEvolutionTargetSpecies',mon,c[mode],item,0,0,c['CHECK_EVO'])==c['SPECIES_'+z])
 wrong=c['ITEM_DUBIOUS_DISC'] if b!='DUBIOUS_DISC' else c['ITEM_UPGRADE']
 ck(a+' rejects wrong item',invoke('GetEvolutionTargetSpecies',mon,c['EVO_MODE_ITEM_USE'],wrong,0,0,c['CHECK_EVO'])==c['SPECIES_NONE'])
wr(value,c['ITEM_EVERSTONE']);invoke('SetMonData',mon,c['MON_DATA_HELD_ITEM'],value)
ck('Everstone still prevents item evolution',invoke('GetEvolutionTargetSpecies',mon,c['EVO_MODE_ITEM_USE'],c['ITEM_KINGS_ROCK'],0,0,c['CHECK_EVO'])==c['SPECIES_NONE'])
lib.shutdown()
(D/'validation.json').write_text(json.dumps(dict(checks=checks,user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),'direct evolution item checks',flush=True)
