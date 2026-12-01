@ Blank Plate research; guardian actors/battles are wired in the SOS feature.
LegendsPlates_BirchOffer::
    lockall
    faceplayer
    setspeaker SP_NAME_BIRCH
    msgbox LegendsPlates_Text_Offer, MSGBOX_DEFAULT
    setspeaker SP_NAME_PLAYER
    msgbox LegendsPlates_Text_Stirring, MSGBOX_DEFAULT
    setspeaker SP_NAME_BIRCH
    msgbox LegendsPlates_Text_Listen, MSGBOX_YESNO
    goto_if_eq VAR_RESULT, NO, LegendsPlates_Decline
    special LegendsPlates_BeginResearch
    goto_if_ne VAR_RESULT, 1, LegendsPlates_Full
    setspeaker SP_NAME_NONE
    playfanfare MUS_OBTAIN_ITEM
    msgbox LegendsPlates_Text_Received, MSGBOX_DEFAULT
    waitfanfare
    setvar VAR_0x8004, 17
    special LegendsPlates_ReadEngraving
    msgbox gStringVar4, MSGBOX_DEFAULT
    setspeaker SP_NAME_PLAYER
    msgbox LegendsPlates_Text_Promise, MSGBOX_DEFAULT
    setspeaker SP_NAME_BIRCH
    msgbox LegendsPlates_Text_Research, MSGBOX_DEFAULT
    goto LegendsPlates_BirchMeadowLead
LegendsPlates_Decline:
    msgbox LegendsPlates_Text_Later, MSGBOX_DEFAULT
    goto LegendsPlates_End
LegendsPlates_Full:
    setspeaker SP_NAME_BIRCH
    msgbox LegendsPlates_Text_Full, MSGBOX_DEFAULT
    goto LegendsPlates_End
LegendsPlates_BirchAwakening::
    lockall
    faceplayer
    setspeaker SP_NAME_PLAYER
    msgbox LegendsPlates_Text_Return, MSGBOX_DEFAULT
    setspeaker SP_NAME_BIRCH
    msgbox LegendsPlates_Text_Whole, MSGBOX_DEFAULT
    special LegendsPlates_Awaken
    goto_if_ne VAR_RESULT, 1, LegendsPlates_Full
    setspeaker SP_NAME_NONE
    playfanfare MUS_OBTAIN_ITEM
    msgbox LegendsPlates_Text_Awakened, MSGBOX_DEFAULT
    waitfanfare
    setvar VAR_0x8004, 18
    special LegendsPlates_ReadEngraving
    msgbox gStringVar4, MSGBOX_DEFAULT
    setspeaker SP_NAME_PLAYER
    msgbox LegendsPlates_Text_Answer, MSGBOX_DEFAULT
    setspeaker SP_NAME_BIRCH
    msgbox LegendsPlates_Text_Bond, MSGBOX_DEFAULT
    setspeaker SP_NAME_PLAYER
    special LegendsPlates_SenseNext
    msgbox gStringVar4, MSGBOX_DEFAULT
    goto LegendsPlates_End
LegendsPlates_BirchFinalLead::
    lockall
    faceplayer
    setspeaker SP_NAME_BIRCH
    msgbox LegendsPlates_Text_FinalAdvice, MSGBOX_DEFAULT
    setspeaker SP_NAME_PLAYER
    special LegendsPlates_SenseNext
    msgbox gStringVar4, MSGBOX_DEFAULT
LegendsPlates_End:
    setspeaker SP_NAME_NONE
    releaseall
    end
LegendsPlates_Text_Offer:
    .string "There is another find I'd like you\nto examine. We call it a Blank Plate.\pIt was recovered near a rift, but\nit gives our instruments no reading.$"
LegendsPlates_Text_Stirring:
    .string "Wait... There was a pulse just now.\nDid you feel that?\pIt feels familiar. I can't explain\nwhy, but it doesn't feel empty.$"
LegendsPlates_Text_Listen:
    .string "I felt nothing. Perhaps it responds\nto you in a way we can't measure.\pWould you carry it? We can record\nany new leads in your quest log.$"
LegendsPlates_Text_Received:
    .string "{PLAYER} received the Blank Plate!\pThe Silent Plate was added\nto the quest log.$"
LegendsPlates_Text_Promise:
    .string "I'll keep it with me. If I feel\nthat pulse again, I'll follow it.$"
LegendsPlates_Text_Research:
    .string "Carefully, {PLAYER}. Record what you\nfind before drawing conclusions.\pUse the Plate from your Bag to\ncheck its awakened resonances.$"
LegendsPlates_Text_Later:
    .string "Of course. I'll keep it safe here.\nAsk me when you feel ready.$"
LegendsPlates_Text_Full:
    .string "Bring the Plate and make room in\nyour Bag, then speak to me again.$"
LegendsPlates_Text_Return:
    .string "Professor, all seventeen patterns\nare awake. Listen...\pThat pulse is coming from every\nPlate. They're answering this one.$"
LegendsPlates_Text_Whole:
    .string "And the blank surface is changing.\nHold it steady, {PLAYER}.$"
LegendsPlates_Text_Awakened:
    .string "The Blank Plate became\nthe Legend Plate!$"
LegendsPlates_Text_Answer:
    .string "They're all here. I can feel them.\nBut this isn't where it ends.\pSomething is still waiting\nfor me to understand.$"
LegendsPlates_Text_Bond:
    .string "Then we'll keep looking together.\nThis is more than an artifact.\pWhatever connects you to it,\nyou don't have to face it alone.$"

LegendsPlates_BirchMeadowLead::
    lockall
    faceplayer
    setspeaker SP_NAME_PLAYER
    msgbox LegendsPlates_Text_MeadowPulse, MSGBOX_DEFAULT
    setspeaker SP_NAME_BIRCH
    msgbox LegendsPlates_Text_MeadowLead, MSGBOX_DEFAULT
    setvar VAR_0x8004, 3
    special LegendsPlates_ActivateQuest
    goto LegendsPlates_End
LegendsPlates_MeadowGuardian::
    goto LegendsPlates_Guardian
LegendsPlates_Guardian::
    lockall
    faceplayer
    special LegendsPlates_CheckGuardian
    goto_if_eq VAR_RESULT, 2, LegendsPlates_GuardianClaim
    goto_if_ne VAR_RESULT, 1, LegendsPlates_End
    setspeaker SP_NAME_PLAYER
    msgbox LegendsPlates_Text_GuardianFound, MSGBOX_DEFAULT
    setspeaker SP_NAME_NONE
    msgbox LegendsPlates_Text_MeadowChallenge, MSGBOX_YESNO
    goto_if_eq VAR_RESULT, NO, LegendsPlates_End
    closemessage
    special LegendsPlates_CheckGuardian
    special LegendsSOS_StartGuardian
    goto_if_eq VAR_RESULT, 2, LegendsPlates_MeadowNeedParty
    goto_if_ne VAR_RESULT, 1, LegendsPlates_End
    waitstate
    special LegendsPlates_CheckGuardian
    goto_if_ne VAR_RESULT, 2, LegendsPlates_End
LegendsPlates_GuardianClaim:
    setspeaker SP_NAME_PLAYER
    msgbox LegendsPlates_Text_MeadowCalm, MSGBOX_DEFAULT
    special LegendsPlates_CheckGuardian
    special LegendsPlates_CollectResonance
    goto_if_ne VAR_RESULT, 1, LegendsPlates_MeadowFull
    setspeaker SP_NAME_NONE
    playfanfare MUS_OBTAIN_ITEM
    msgbox LegendsPlates_Text_GuardianReceived, MSGBOX_DEFAULT
    waitfanfare
    special LegendsPlates_ReadEngraving
    msgbox gStringVar4, MSGBOX_DEFAULT
    closemessage
    setflag FLAG_TEMP_13
    removeobject VAR_0x8006
    setspeaker SP_NAME_PLAYER
    msgbox LegendsPlates_Text_GuardianAnswer, MSGBOX_DEFAULT
    special LegendsPlates_SenseNext
    msgbox gStringVar4, MSGBOX_DEFAULT
    goto LegendsPlates_End
LegendsPlates_MeadowNeedParty:
    setspeaker SP_NAME_NONE
    msgbox LegendsPlates_Text_MeadowTwo, MSGBOX_DEFAULT
    goto LegendsPlates_End
LegendsPlates_MeadowFull:
    setspeaker SP_NAME_NONE
    msgbox LegendsPlates_Text_MeadowRoom, MSGBOX_DEFAULT
    goto LegendsPlates_End
LegendsPlates_Text_MeadowPulse:
    .string "There it is again... That pulse.\nIt's coming from Petalburg Woods.\pI know that sounds strange, but\nI think something is waiting there.$"
LegendsPlates_Text_MeadowLead:
    .string "Then start with the western clearing.\nI'll add the lead to your quest log.\pTake two battle-ready partners.\nWe don't know what you'll find.$"
LegendsPlates_Text_MeadowFound:
    .string "The Plate is warm... You're the one\nI've been feeling, aren't you?\pYou're guarding something. All right.\nLet me show you why I'm here.$"
LegendsPlates_Text_MeadowChallenge:
    .string "Challenge the guardian?\nIts allies may answer its call.$"
LegendsPlates_Text_MeadowCalm:
    .string "Easy. We're done fighting.\nI can feel the Plate answering you.$"
LegendsPlates_Text_MeadowReceived:
    .string "The Meadow Plate's resonance awoke!\pIts Plate was secured in the Bag.$"
LegendsPlates_Text_MeadowAnswer:
    .string "That wasn't just a feeling...\nFor a moment, I understood it.\pOne pattern is awake.\nThere are still sixteen more.$"
LegendsPlates_Text_MeadowTwo:
    .string "Bring at least two battle-ready\nPokémon before challenging it.$"
LegendsPlates_Text_MeadowRoom:
    .string "Make room for the Plate.\nThe guardian will wait here.$"

LegendsPlates_Text_GuardianFound:
    .string "The resonance is strongest here.\nYou feel it too, don't you?\pIf you're guarding that Plate,\nlet me show you why I'm here.$"
LegendsPlates_Text_GuardianReceived:
    .string "{PLAYER} secured the {STR_VAR_1}!\pIts resonance answered\nthe Blank Plate.$"
LegendsPlates_Text_GuardianAnswer:
    .string "Another echo... I can feel\nwhere it's coming from.$"
LegendsPlates_Text_FinalAdvice:
    .string "The Legend Plate is still calling?\nThen follow it carefully, {PLAYER}.\pWhatever answers, remember that\nthis is your choice.$"

LegendsPlates_ArceusAudience::
    lockall
    special LegendsPlates_CheckAudience
    goto_if_ne VAR_RESULT, 1, LegendsPlates_End
    setvar VAR_TEMP_1, 0
    setspeaker SP_NAME_PLAYER
    msgbox LegendsPlates_Text_LastPulse, MSGBOX_DEFAULT
    closemessage
    applymovement LOCALID_PLAYER, LegendsPlates_FaceNorth
    waitmovement 0
    fadescreen FADE_TO_WHITE
    clearflag FLAG_TEMP_14
    addobject LOCALID_PLATE_ARCEUS
    playmoncry SPECIES_ARCEUS, CRY_MODE_NORMAL
    fadescreen FADE_FROM_WHITE
    waitmoncry
    setspeaker SP_NAME_NONE
    msgbox LegendsPlates_Text_Voice, MSGBOX_DEFAULT
    setspeaker SP_NAME_ARCEUS
    msgbox LegendsPlates_Text_ArceusGreeting, MSGBOX_DEFAULT
    setspeaker SP_NAME_PLAYER
    msgbox LegendsPlates_Text_PlayerRecognition, MSGBOX_DEFAULT
    setspeaker SP_NAME_ARCEUS
    msgbox LegendsPlates_Text_Connection, MSGBOX_DEFAULT
    setspeaker SP_NAME_PLAYER
    msgbox LegendsPlates_Text_PlayerQuestion, MSGBOX_DEFAULT
    setspeaker SP_NAME_ARCEUS
    msgbox LegendsPlates_Text_ArceusAnswer, MSGBOX_DEFAULT
    msgbox LegendsPlates_Text_MeetAgain, MSGBOX_DEFAULT
    closemessage
    fadescreen FADE_TO_WHITE
    removeobject LOCALID_PLATE_ARCEUS
    setflag FLAG_TEMP_14
    fadescreen FADE_FROM_WHITE
    special LegendsPlates_FinishAudience
    setspeaker SP_NAME_PLAYER
    msgbox LegendsPlates_Text_AfterArceus, MSGBOX_DEFAULT
    goto LegendsPlates_End
LegendsPlates_FaceNorth:
    face_up
    step_end
LegendsPlates_Text_LastPulse:
    .string "This is it. All seventeen echoes\nare answering the same voice.$"
LegendsPlates_Text_Voice:
    .string "A voice reaches you without a sound.\nIt speaks directly into your mind.$"
LegendsPlates_Text_ArceusGreeting:
    .string "Thou hast followed each echo\nand heard what others could not.$"
LegendsPlates_Text_PlayerRecognition:
    .string "Arceus... I know that voice.\nWhy does it feel like part of me?$"
LegendsPlates_Text_Connection:
    .string "A spark of Mine abides within thee.\nAcross the rifts, it remembers.\pYet thy path belongs to thee,\n{PLAYER}. Thy choices are thine.$"
LegendsPlates_Text_PlayerQuestion:
    .string "Then the Plates were answering\nthat part of me?\pWhat am I supposed to do with it?$"
LegendsPlates_Text_ArceusAnswer:
    .string "That answer must be lived.\nFor now, walk beside thy companions.$"
LegendsPlates_Text_MeetAgain:
    .string "We shall meet again.$"
LegendsPlates_Text_AfterArceus:
    .string "Wait...!\pGone. But that warmth is still here.\nI'll find the rest of the answer.$"
