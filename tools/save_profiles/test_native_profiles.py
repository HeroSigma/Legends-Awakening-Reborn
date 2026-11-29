"""Export or verify isolated full 60-box battery saves for the Windows profile tests."""
from pathlib import Path
import sys,json,hashlib
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_pc_integration.py').read_text().split('start(0)')[0],'helpers','exec'))
D=R/'docs/features/save-profiles';D.mkdir(parents=True,exist_ok=True)
F=R/'.la_work/save-profiles-native';F.mkdir(parents=True,exist_ok=True)
checks=[]
def check(n,v):checks.append(dict(test=n,passed=bool(v)));assert v,n
def export(path):
 data=bytearray()
 for sector in range(32):
  invoke('ReadFlash',sector,0,symbols['gSaveDataBuffer'],4096)
  for i in range(0,4096,4):data.extend(rd(symbols['gSaveDataBuffer']+i).to_bytes(4,'little'))
 path.write_bytes(data)
def import_save(path):
 data=path.read_bytes()[:131072]
 for sector in range(32):
  for i in range(0,4096,4):wr(symbols['gSaveDataBuffer']+i,int.from_bytes(data[sector*4096+i:sector*4096+i+4],'little'))
  assert invoke('ProgramFlashSectorAndVerify',sector,symbols['gSaveDataBuffer'])==0
for slot,diff,species in [(1,1,25),(2,2,133)]:
 start(slot-1)
 if '--verify' not in sys.argv:
  check(str(slot)+'_enable_full_60_boxes',invoke('StorageChangeMode',1,1)==1)
  invoke('SetCurrentDifficultyLevel',diff)
  invoke('ScriptGiveMon',species,12,0)
  check(str(slot)+'_write_box60',invoke('StorageWriteMon',59,29,symbols['gParties'])==1)
  check(str(slot)+'_save_first_generation',invoke('TrySavingData',0)==1)
  check(str(slot)+'_save_recovery_generation',invoke('TrySavingData',0)==1)
  export(F/('Slot'+str(slot)+'.sav'))
 else:
  path=F/('RestoredSlot'+str(slot)+'.sav')
  import_save(path)
  invoke('StorageInitialize')
  check(str(slot)+'_load_profile',invoke('LoadGameSave',0)==1)
  check(str(slot)+'_independent_difficulty',invoke('GetCurrentDifficultyLevel')==diff)
  check(str(slot)+'_independent_party',invoke('GetMonData3',symbols['gParties'],18,0)==species)
  check(str(slot)+'_retains_60_boxes',invoke('GetStorageBoxCount')==60)
  check(str(slot)+'_retains_final_box_Pokemon',invoke('GetBoxMonDataAt',59,29,18)==species)
  # Damage the newest generation; recovery must remain inside this profile.
  check(str(slot)+'_find_recovery_banks',invoke('LaCollectionFind',0x03007400,0x03007404)==1)
  bank=rd(0x03007404)
  invoke('ReadFlash',bank*16,0,symbols['gSaveDataBuffer'],4096)
  a=symbols['gSaveDataBuffer']+256;wr(a,rd(a,1)^1,1)
  check(str(slot)+'_inject_bad_sector',invoke('ProgramFlashSectorAndVerify',bank*16,symbols['gSaveDataBuffer'])==0)
  invoke('StorageInitialize')
  check(str(slot)+'_recover_other_generation',invoke('LoadGameSave',0)==1)
  check(str(slot)+'_recovery_keeps_difficulty',invoke('GetCurrentDifficultyLevel')==diff)
  check(str(slot)+'_recovery_keeps_box60',invoke('GetBoxMonDataAt',59,29,18)==species)
 lib.shutdown()
label='native-validation' if '--verify' in sys.argv else 'fixture-validation'
(D/(label+'.json')).write_text(json.dumps(dict(checks=checks,user_save_loaded=False,rom_sha256=hashlib.sha256((R/'pokeemerald.gba').read_bytes()).hexdigest()),indent=2)+'\n')
print('PASS',len(checks),label,'checks',flush=True)
