"""Old Plate saves, pending deliveries, finale receipts and rendered dialogue widths."""
from pathlib import Path
R=Path.cwd()
s=(R/'tools/la_world/storage/test_plate_guardian_chain.py').read_text().split('start(0)')[0]
s=s.replace("extra=['FLAG_SYS_GAME_CLEAR'","extra=['FLAG_LA_PLATE_ACTIVE_BASE','FLAG_LA_PLATE_WON_BASE','FLAG_SYS_GAME_CLEAR'")
exec(compile(s,'chain_helpers','exec'))
D=R/'docs/features/plate-guardian-chain/migration';D.mkdir(exist_ok=True)
start(0)
invoke('VarSet',c['VAR_LA_RIFT_TRACKER'],2);invoke('LegendsPlates_StartResearch')
for site in manifest['sites']:invoke('AddBagItem',c['ITEM_'+site['plate'].upper()+'_PLATE'],1)
invoke('AddBagItem',c['ITEM_LEGEND_PLATE'],1)
ck('owned Plates do not supply guardian receipts',invoke('LegendsPlates_CountCompleted')==0)
g,n=mapid('Sinnoh_Spear_Pillar');warp(g,n,15,13)
invoke('LegendsPlates_CheckAudience');ck('owned Legend Plate cannot start audience',rd(symbols['gSpecialVar_Result'],2)==0)
special('LegendsPlates_ActivateQuest',3)
wr(symbols['gBattleOutcome'],c['B_OUTCOME_WON'],1);special('LegendsPlates_RecordGuardianResult',3)
invoke('LegendsPlates_SenseNext');ck('pending Meadow does not advance to Fist',qs(3)==2 and qs(5)==0)
special('LegendsPlates_CollectResonance',3)
invoke('FlagClear',c['FLAG_LA_PLATE_ACTIVE_BASE']+5)
ck('simulated old Meadow save has no new lead',qs(5)==0)
invoke('LegendsPlates_SenseNext');ck('old Meadow receipt catches up to Fist',qs(5)==1 and invoke('LegendsPlates_CountCompleted')==1)
ck('catch-up does not duplicate Meadow',qty('Meadow')==1)
# Old awakened receipt remains valid and now exposes the separate final meeting.
for i in range(17):
 invoke('FlagSet',c['FLAG_LA_PLATE_WON_BASE']+i)
 invoke('FlagClear',c['FLAG_LA_PLATE_ACTIVE_BASE']+i)
invoke('FlagSet',c['FLAG_LA_LEGEND_PLATE_AWAKENED'])
warp(g,n,15,13)
ck('old awakened save receives new audience trigger',invoke('VarGet',c['VAR_TEMP_1'])==1)
ck('old awakened save awaits audience',invoke('LegendsPlates_QuestState',c['LA_QUEST_PLATES'])==1)
gl,nl=mapid('LittlerootTown_ProfessorBirchsLab');warp(gl,nl,6,5)
invoke('LegendsPlates_FinishAudience');ck('cannot finish audience from another map',not invoke('FlagGet',c['FLAG_LA_MET_ARCEUS']))
# Render every authored dialogue line at the widest player name.
name=rd(symbols['gSaveBlock2Ptr'])
for i,v in enumerate([c['CHAR_W']]*7+[255]):wr(name+i,v,1)
invoke('StringCopy',symbols['gStringVar1'],invoke('GetItemName',c['ITEM_MEADOW_PLATE']))
text=(R/'data/scripts/legends_plates.inc').read_text()
message_labels=re.findall(r'^(LegendsPlates_Text_\w+):\n\s*\.string',text,re.M)
widths=[]
def measure(label,text):
 rows=[[]]
 for value in text:
  if value in [250,251,254]:rows.append([])
  else:rows[-1].append(value)
 for row,line in enumerate(rows):
  for i,value in enumerate(line+[255]):wr(0x03007400+i,value,1)
  w=invoke('GetStringWidth',c['FONT_NORMAL'],0x03007400,0)
  widths.append(dict(label=label,row=row,width=w))
  ck('dialogue fits '+label+' '+str(row),w<=208)
for label in message_labels:
 invoke('StringExpandPlaceholders',symbols['gStringVar4'],symbols[label])
 measure(label,raw(symbols['gStringVar4']))
# Every destination clue, including the pre-League warning, is measured too.
invoke('FlagClear',c['FLAG_LA_LEGEND_PLATE_AWAKENED'])
for step,i in enumerate(manifest['lead_order']):
 for j in range(17):
  invoke('FlagClear',c['FLAG_LA_PLATE_WON_BASE']+j)
  invoke('FlagClear',c['FLAG_LA_PLATE_ACTIVE_BASE']+j)
 for j in manifest['lead_order'][:step]:invoke('FlagSet',c['FLAG_LA_PLATE_WON_BASE']+j)
 invoke('FlagSet',c['FLAG_LA_PLATE_ACTIVE_BASE']+i)
 invoke('LegendsPlates_SenseNext')
 measure(manifest['sites'][i]['plate']+' clue',raw(symbols['gStringVar4']))
lib.shutdown()
(D/'validation.json').write_text(json.dumps(dict(checks=checks,widths=widths,user_save_loaded=False),indent=2)+'\n')
print('PASS',len(checks),'migration and dialogue checks',flush=True)
