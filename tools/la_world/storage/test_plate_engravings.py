from pathlib import Path
R=Path.cwd()
exec(compile((R/'tools/la_world/storage/test_legends_plates.py').read_text().split('checks=[]')[0], 'setup', 'exec'))
D=R/'.la_work/plate-engravings';D.mkdir(exist_ok=True)
start(0)
def raw(p):
 out=[]
 for i in range(512):
  b=rd(p+i,1)
  if b==255:return bytes(out)
  out.append(b)
 raise AssertionError('unterminated message')
def call(name,i):
 wr(symbols['gSpecialVar_0x8004'],i,2)
 invoke(name)
 return rd(symbols['gSpecialVar_Result'],2)
def clue():
 invoke('LegendsPlates_SenseNext')
 return raw(symbols['gStringVar4'])
items=plates+['BLANK','LEGEND']
texts=[]
for i,name in enumerate(items):
 item=c['ITEM_'+name+'_PLATE']
 wr(symbols['gSpecialVar_0x8004'],i,2)
 invoke('LegendsPlates_ReadEngraving')
 text=raw(symbols['gStringVar4'])
 assert text and len(text)<200,name
 texts.append(text)
 wr(symbols['gSpecialVar_0x8004'],i,2)
 invoke('LegendsPlates_ReadEngraving')
 assert raw(symbols['gStringVar4'])==text,name
assert len(set(texts))==19
invoke('VarSet',c['VAR_LA_RIFT_TRACKER'],2)
assert invoke('LegendsPlates_StartResearch')==1
quiet=clue()
assert call('LegendsPlates_ActivateQuest',3)==1
lead=clue()
assert lead!=quiet
wr(symbols['gBattleOutcome'],c['B_OUTCOME_WON'],1)
assert call('LegendsPlates_RecordGuardianResult',3)==1
assert clue()==lead
assert call('LegendsPlates_CollectResonance',3)==1
assert clue()!=lead
# A successful guardian receipt awakens the next authored lead.
assert invoke('LegendsQuest_State',c['LA_QUEST_PLATE_FIRST']+5)==1
for i in range(17):
 if i==3:continue
 call('LegendsPlates_ActivateQuest',i)
 call('LegendsPlates_RecordGuardianResult',i)
 assert call('LegendsPlates_CollectResonance',i)==1
assert clue()!=quiet
invoke('GoToBagMenu',0,c['BAG_EQUIPMENT'],symbols['CB2_ReturnToField']|1)
wr(symbols['gMain']+4,symbols['CB2_Bag']|1);frames(180);wait('Task_BagMenu_HandleInput')
index=next(i for i in range(invoke('BagCategory_Count',c['BAG_EQUIPMENT'])) if invoke('BagCategory_GetItem',c['BAG_EQUIPMENT'],i)==c['ITEM_MEADOW_PLATE'])
for i in range(index):tap(128)
tap(1);frames(20);tap(1);frames(100)
capture('meadow_engraving')
assert raw(symbols['gStringVar4']).startswith(texts[3])
for i in range(30):
 if active('Task_BagMenu_HandleInput'):break
 tap(1);frames(60)
for i in range(3):tap(2);frames(60)
assert rd(symbols['gMain']+4)==symbols['CB2_Overworld']|1
print('PASS: 19 distinct engravings, script buffers, active/pending/claimed clues and final Birch lead',flush=True)
lib.shutdown()
