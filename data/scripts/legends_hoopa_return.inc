@ Hoopa is identified before anyone uses its name, then opens the crossing.
LegendsHoopa_Identify:
    goto_if_set FLAG_LA_KNOWS_HOOPA, LegendsHoopa_Return
    playse SE_POKENAV_ON
    setspeaker SP_NAME_NONE
    msgbox HoopaStory_Text_Dex, MSGBOX_DEFAULT
    setspeaker SP_NAME_PLAYER
    msgbox HoopaStory_Text_Name, MSGBOX_DEFAULT
    setvar VAR_0x8004, SPECIES_HOOPA
    special SetSeenMon
    setflag FLAG_LA_KNOWS_HOOPA
LegendsHoopa_Return:
    return

LegendsHoopa_ReturnStaging:
    clearflag FLAG_LA_HOOPA_COMPANION
    setflag FLAG_HIDE_MT_CHIMNEY_TEAM_MAGMA
    setflag FLAG_HIDE_MT_CHIMNEY_TEAM_AQUA
    clearflag FLAG_TEMP_2
    clearflag FLAG_TEMP_3
    clearflag FLAG_TEMP_5
    clearflag FLAG_TEMP_6
    clearflag FLAG_TEMP_7
    setflag FLAG_TEMP_8
    setobjectxyperm LOCALID_LA_BLUE_CHIMNEY, 12, 8
    setobjectxyperm LOCALID_LA_CHIMNEY_CHARIZARD, 8, 8
    setobjectxyperm LOCALID_LA_CHIMNEY_RED, 14, 7
    setobjectxyperm LOCALID_LA_CHIMNEY_PIKACHU, 15, 7
    setobjectxyperm LOCALID_ASHES_CHIMNEY_MAY, 13, 8
    setobjectxyperm LOCALID_LA_CHIMNEY_MAY_PARTNER, 13, 7
    setobjectxyperm LOCALID_ASHES_CHIMNEY_HOOPA, 10, 7
    return

LegendsHoopa_LegacyReturnRedirect::
    lockall
    warp MAP_MT_CHIMNEY, 10, 8
    waitstate
    end

LegendsHoopa_ChimneyReturn::
    lockall
    hidefollower
    turnobject LOCALID_LA_BLUE_CHIMNEY, DIR_WEST
    turnobject LOCALID_LA_CHIMNEY_RED, DIR_WEST
    turnobject LOCALID_ASHES_CHIMNEY_MAY, DIR_WEST
    applymovement LOCALID_PLAYER, Ashes_Movement_ArrivalLookAround
    waitmovement 0
    setspeaker SP_NAME_PLAYER
    msgbox HoopaStory_Text_Back, MSGBOX_DEFAULT
    setspeaker SP_NAME_MAY
    msgbox HoopaStory_Text_Seconds, MSGBOX_DEFAULT
    setspeaker SP_NAME_BLUE
    msgbox HoopaStory_Text_TooSoon, MSGBOX_DEFAULT
    setspeaker SP_NAME_PLAYER
    msgbox HoopaStory_Text_WaitForHim, MSGBOX_DEFAULT
    closemessage
    applymovement LOCALID_PLAYER, HoopaStory_Move_ClearRing
    waitmovement 0
    playse SE_WARP_IN
    setvar VAR_0x8004, LOCALID_ASHES_CHIMNEY_HOOPA
    setvar VAR_0x8005, FALSE
    callnative PlayDewfordHoopaAnimation
    delay 32
    clearflag FLAG_TEMP_8
    addobject LOCALID_LA_RETURN_WALLY
    applymovement LOCALID_LA_RETURN_WALLY, HoopaStory_Move_WallyOut
    waitmovement 0
    addobject LOCALID_LA_RETURN_KIRLIA
    applymovement LOCALID_LA_RETURN_KIRLIA, HoopaStory_Move_KirliaOut
    waitmovement 0
    playmoncry SPECIES_KIRLIA, CRY_MODE_NORMAL
    setspeaker SP_NAME_MAY
    msgbox HoopaStory_Text_WallyShock, MSGBOX_DEFAULT
    setspeaker SP_NAME_RED
    msgbox HoopaStory_Text_RedRelief, MSGBOX_DEFAULT
    setspeaker SP_NAME_WALLY
    msgbox HoopaStory_Text_WallyHome, MSGBOX_DEFAULT
    setspeaker SP_NAME_PLAYER
    msgbox HoopaStory_Text_BroughtYouBack, MSGBOX_DEFAULT
    setspeaker SP_NAME_BLUE
    msgbox HoopaStory_Text_WhatHappened, MSGBOX_DEFAULT
    setspeaker SP_NAME_WALLY
    msgbox HoopaStory_Text_WallyAccount, MSGBOX_DEFAULT
    setspeaker SP_NAME_PLAYER
    msgbox HoopaStory_Text_TimeDifference, MSGBOX_DEFAULT
    setspeaker SP_NAME_MAY
    msgbox HoopaStory_Text_ClockProof, MSGBOX_DEFAULT
    closemessage
    playse SE_WARP_OUT
    callnative LegendsHoopa_ShowStandalone
    call LegendsHoopa_Identify
    applymovement LOCALID_ASHES_CHIMNEY_HOOPA, HoopaStory_Move_HoopaCloser
    waitmovement 0
    playmoncry SPECIES_HOOPA, CRY_MODE_NORMAL
    waitmoncry
    setspeaker SP_NAME_HOOPA
    msgbox HoopaStory_Text_FirstThought, MSGBOX_DEFAULT
    setspeaker SP_NAME_PLAYER
    msgbox HoopaStory_Text_HearingYou, MSGBOX_DEFAULT
    setspeaker SP_NAME_MAY
    msgbox HoopaStory_Text_OnlyCry, MSGBOX_DEFAULT
    setspeaker SP_NAME_HOOPA
    msgbox HoopaStory_Text_Stay, MSGBOX_DEFAULT
    setspeaker SP_NAME_PLAYER
    msgbox HoopaStory_Text_Accept, MSGBOX_DEFAULT
    setflag FLAG_LA_UNDERSTANDS_POKEMON
    setspeaker SP_NAME_BLUE
    msgbox HoopaStory_Text_NewQuestions, MSGBOX_DEFAULT
    setspeaker SP_NAME_RED
    msgbox HoopaStory_Text_CallParadigm, MSGBOX_DEFAULT
    closemessage
    playse SE_POKENAV_CALL
    setspeaker SP_NAME_PLAYER
    msgbox HoopaStory_Text_CallStart, MSGBOX_DEFAULT
    setspeaker SP_NAME_BIRCH
    msgbox HoopaStory_Text_ParadigmAnswer, MSGBOX_DEFAULT
    setspeaker SP_NAME_PLAYER
    msgbox HoopaStory_Text_ReportTime, MSGBOX_DEFAULT
    setspeaker SP_NAME_BIRCH
    msgbox HoopaStory_Text_TimeShock, MSGBOX_DEFAULT
    setspeaker SP_NAME_PLAYER
    msgbox HoopaStory_Text_ReportGiovannis, MSGBOX_DEFAULT
    setspeaker SP_NAME_BLUE
    msgbox HoopaStory_Text_BlueShock, MSGBOX_DEFAULT
    setspeaker SP_NAME_RED
    msgbox HoopaStory_Text_RedShock, MSGBOX_DEFAULT
    setspeaker SP_NAME_OAK
    msgbox HoopaStory_Text_OakShock, MSGBOX_DEFAULT
    setspeaker SP_NAME_PLAYER
    msgbox HoopaStory_Text_ReportHoopa, MSGBOX_DEFAULT
    setspeaker SP_NAME_BIRCH
    msgbox HoopaStory_Text_NextSteps, MSGBOX_DEFAULT
    closemessage
    playse SE_POKENAV_HANG_UP
    setspeaker SP_NAME_MAY
    msgbox HoopaStory_Text_EscortWally, MSGBOX_DEFAULT
    setspeaker SP_NAME_WALLY
    msgbox HoopaStory_Text_ThankYou, MSGBOX_DEFAULT
    setspeaker SP_NAME_PLAYER
    msgbox HoopaStory_Text_OurWayHome, MSGBOX_DEFAULT
    closemessage
    removeobject LOCALID_ASHES_CHIMNEY_HOOPA
    setflag FLAG_TEMP_7
    setvar VAR_LA_ASHES_STATE, 6
    goto_if_set FLAG_LA_HOOPA_JOINED, LegendsHoopa_ReturnFinish
    setflag FLAG_LA_HOOPA_COMPANION
    call LegendsAshes_TryHoopaGift
LegendsHoopa_ReturnFinish:
    goto LegendsAshes_End

LegendsHoopa_WallyAfter::
    lockall
    faceplayer
    setspeaker SP_NAME_WALLY
    msgbox HoopaStory_Text_ThankYou, MSGBOX_DEFAULT
    goto LegendsAshes_End
LegendsHoopa_CompanionTalk:
    setspeaker SP_NAME_HOOPA
    msgbox HoopaStory_Text_Companion, MSGBOX_DEFAULT
    goto LegendsAshes_End

HoopaStory_Move_ClearRing:
    walk_left
    face_right
    step_end
HoopaStory_Move_WallyOut:
    walk_down
    walk_down
    walk_left
    face_up
    step_end
HoopaStory_Move_KirliaOut:
    walk_down
    walk_down
    face_up
    step_end
HoopaStory_Move_HoopaCloser:
    walk_down
    face_left
    step_end

HoopaStory_Text_Dex:
    .string "Pokédex: Hoopa, the Mischief Pokémon.\pPsychic- and Ghost-type.\pIts rings bend space, carrying things\nfrom one place to another.$"

HoopaStory_Text_Name:
    .string "Hoopa… That's your name?\nYou made the ring near Dewford!$"

HoopaStory_Text_Back:
    .string "Mt. Chimney… We're back!$"

HoopaStory_Text_Seconds:
    .string "Already? You only just went in!\nWhy did you come back?$"

HoopaStory_Text_TooSoon:
    .string "It's been seconds. Did the crossing\nthrow you straight back out?$"

HoopaStory_Text_WaitForHim:
    .string "No. We made it to Silph.\nWait… He was right behind me!$"

HoopaStory_Text_WallyShock:
    .string "Wally?! And Kirlia!\nYou're both here!$"

HoopaStory_Text_RedRelief:
    .string "You brought him back.\nGood work. Both of you.$"

HoopaStory_Text_WallyHome:
    .string "May? Red? Blue?\nWe're really back in Hoenn?$"

HoopaStory_Text_BroughtYouBack:
    .string "We are. You're safe now, Wally.\nI wasn't leaving you there.$"

HoopaStory_Text_WhatHappened:
    .string "Hold on. You reached Kanto and\nrescued him in a few seconds?$"

HoopaStory_Text_WallyAccount:
    .string "It felt so long in that building.\nRocket kept watching Kirlia.\pThey wanted her to find the places\nwhere the air felt wrong.$"

HoopaStory_Text_TimeDifference:
    .string "I crossed a city and fought my way\nup through Silph. It wasn't seconds.\pOutside those rooms, everything\nfelt as if it was holding its breath.$"

HoopaStory_Text_ClockProof:
    .string "Your marker vanished from my screen.\nI barely had time to call your name.$"

HoopaStory_Text_FirstThought:
    .string "(That was fun!)\p(I haven't had an adventure\nlike that in a very long time.)$"

HoopaStory_Text_HearingYou:
    .string "That voice… Hoopa?\nAre you speaking inside my head?$"

HoopaStory_Text_OnlyCry:
    .string "You're answering it?\nAll I heard was Hoopa's cry.$"

HoopaStory_Text_Stay:
    .string "(You can hear me! How interesting.)\p(I think I'll stay near you.\nThere will be more fun, won't there?)$"

HoopaStory_Text_Accept:
    .string "I don't know how, but I understand.\pThen stay with me, Hoopa.\nWe'll figure this out together.$"

HoopaStory_Text_NewQuestions:
    .string "You can understand Pokémon now?\nThat crossing raised more questions.$"

HoopaStory_Text_CallParadigm:
    .string "Let's tell Paradigm before\nwe try to explain any of this.$"

HoopaStory_Text_CallStart:
    .string "Paradigm? It's {PLAYER}.\nWally and Kirlia are safe. We're back.$"

HoopaStory_Text_ParadigmAnswer:
    .string "Birch here. May, are you hearing this?\nWe only just received your warning!$"

HoopaStory_Text_ReportTime:
    .string "We returned to the same ring.\nEveryone says we were gone seconds.\pBut I explored Silph and battled\nRocket. Time wasn't moving with us.$"

HoopaStory_Text_TimeShock:
    .string "A difference that large…\nMay, preserve those timestamps.$"

HoopaStory_Text_ReportGiovannis:
    .string "There's more. There were two\nGiovannis, together in the same room.\pOne was giving the other orders.\nThey escaped through a rift.$"

HoopaStory_Text_BlueShock:
    .string "Two Giovannis?!\nOne of him was already bad enough.$"

HoopaStory_Text_RedShock:
    .string "Then he isn't just moving teams\nthrough those crossings…$"

HoopaStory_Text_OakShock:
    .string "Oak here. Two versions of one man?\pWe'll compare your account with\nSilph's records. Don't assume yet\pthat the time you reached was\nthe same time you left.$"

HoopaStory_Text_ReportHoopa:
    .string "Hoopa opened the way out.\nAnd now I can understand its voice.\pThe others can't hear the words.\nThey only hear it cry.$"

HoopaStory_Text_NextSteps:
    .string "Stay together. Get Wally home safely.\pWe'll study the recording and the\ntime difference with Oak.\pKeep your tracker with you.\nDon't test another crossing alone.$"

HoopaStory_Text_EscortWally:
    .string "I'll take Wally and Kirlia down\nthe mountain and contact his family.\pFlannery knows you're on your way.\nRest before you challenge her.$"

HoopaStory_Text_ThankYou:
    .string "You came all that way for us.\nThank you. I won't forget it.$"

HoopaStory_Text_OurWayHome:
    .string "We all found our way home.\nLet's keep it that way.$"

HoopaStory_Text_Companion:
    .string "(Still here! Stay interesting,\nwon't you? I'm enjoying this.)$"
