LegendsGrotto_Entrance::
    lockall
    special LegendsGrottos_CheckEntrance
    goto_if_eq VAR_RESULT, 0, LegendsGrotto_Locked
    setspeaker SP_NAME_PLAYER
    msgbox LegendsGrotto_Text_Entrance, MSGBOX_YESNO
    goto_if_ne VAR_RESULT, YES, LegendsGrotto_End
    setspeaker SP_NAME_NONE
    closemessage
    special LegendsGrottos_Enter
    waitstate
    releaseall
    end
LegendsGrotto_Locked:
    setspeaker SP_NAME_PLAYER
    msgbox LegendsGrotto_Text_Locked, MSGBOX_DEFAULT
    goto LegendsGrotto_End
LegendsGrotto_Item::
    lockall
    setspeaker SP_NAME_NONE
    special LegendsGrottos_CheckItem
    goto_if_eq VAR_RESULT, 4, LegendsGrotto_Seal
    goto_if_eq VAR_RESULT, 3, LegendsGrotto_Claim
    goto_if_eq VAR_RESULT, 2, LegendsGrotto_Ring
    goto_if_ne VAR_RESULT, 1, LegendsGrotto_Empty
    setspeaker SP_NAME_PLAYER
    msgbox LegendsGrotto_Text_Crystal, MSGBOX_DEFAULT
    setspeaker SP_NAME_NONE
    msgbox LegendsGrotto_Text_Challenge, MSGBOX_YESNO
    goto_if_ne VAR_RESULT, YES, LegendsGrotto_End
    closemessage
    special LegendsGrottos_StartBattle
    goto_if_eq VAR_RESULT, 2, LegendsGrotto_Party
    goto_if_ne VAR_RESULT, 1, LegendsGrotto_End
    waitstate
    special LegendsGrottos_CheckItem
    goto_if_ne VAR_RESULT, 2, LegendsGrotto_End
    setspeaker SP_NAME_PLAYER
    msgbox LegendsGrotto_Text_Won, MSGBOX_DEFAULT
LegendsGrotto_Ring:
    special LegendsGrottos_ClaimRing
    goto_if_eq VAR_RESULT, 2, LegendsGrotto_Full
    goto_if_ne VAR_RESULT, 1, LegendsGrotto_Claim
    setspeaker SP_NAME_NONE
    playfanfare MUS_OBTAIN_ITEM
    msgbox LegendsGrotto_Text_Ring, MSGBOX_DEFAULT
    waitfanfare
    setspeaker SP_NAME_PLAYER
    msgbox LegendsGrotto_Text_Resonance, MSGBOX_DEFAULT
LegendsGrotto_Claim:
    special LegendsGrottos_Claim
    goto_if_eq VAR_RESULT, 2, LegendsGrotto_Full
    goto_if_ne VAR_RESULT, 1, LegendsGrotto_Empty
    setspeaker SP_NAME_NONE
    playfanfare MUS_OBTAIN_ITEM
    msgbox LegendsGrotto_Text_Received, MSGBOX_DEFAULT
    waitfanfare
    closemessage
    setflag FLAG_TEMP_12
    removeobject 1
    goto LegendsGrotto_End
LegendsGrotto_Seal:
    setspeaker SP_NAME_PLAYER
    msgbox LegendsGrotto_Text_Seal, MSGBOX_DEFAULT
    goto LegendsGrotto_End
LegendsGrotto_Party:
    msgbox LegendsGrotto_Text_Party, MSGBOX_DEFAULT
    goto LegendsGrotto_End
LegendsGrotto_Full:
    setspeaker SP_NAME_NONE
    msgbox LegendsGrotto_Text_Full, MSGBOX_DEFAULT
    goto LegendsGrotto_End
LegendsGrotto_Empty:
    msgbox LegendsGrotto_Text_Empty, MSGBOX_DEFAULT
LegendsGrotto_End:
    setspeaker SP_NAME_NONE
    releaseall
    end
LegendsGrotto_Text_Entrance:
    .string "I can hear something inside...\nSecret Power should open a way.\pEnter the hidden grotto?$"
LegendsGrotto_Text_Locked:
    .string "There's a hollow beyond this spot.\nI need a way to open it.$"
LegendsGrotto_Text_Crystal:
    .string "That must be a {STR_VAR_1}.\nBut something's watching it...$"
LegendsGrotto_Text_Challenge:
    .string "A powerful Totem guards the crystal!\nChallenge it with two Pokémon?$"
LegendsGrotto_Text_Won:
    .string "It's letting me approach now.\nI think it was testing us.$"
LegendsGrotto_Text_Ring:
    .string "Found a Z-Power Ring beside\nthe crystal!$"
LegendsGrotto_Text_Resonance:
    .string "The ring and the crystal are reacting.\nI can feel it through my hand!\pLet's try this together when\nwe're ready.$"
LegendsGrotto_Text_Received:
    .string "Obtained {STR_VAR_1}!\nPut it in the Bag.$"
LegendsGrotto_Text_Seal:
    .string "That pressure... It's too strong.\nI'll return after the Hoenn League.$"
LegendsGrotto_Text_Party:
    .string "Bring at least two Pokémon\nthat are ready to battle.$"
LegendsGrotto_Text_Full:
    .string "Your Bag is full. Make room\nand return for your reward.$"
LegendsGrotto_Text_Empty:
    .string "Nothing else has gathered here today.\nCheck again tomorrow.$"
