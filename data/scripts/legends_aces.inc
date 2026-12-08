@ Shared greeting; story wrappers retain their original progression afterwards.
LegendsAces_Interact::
    lockall
    faceplayer
    call LegendsAces_Greeting
    releaseall
    end

LegendsAces_Greeting::
    setspeaker SP_NAME_NONE
    callnative LegendsAces_PrepareInteraction
    playmoncry VAR_0x8004, CRY_MODE_NORMAL
    msgbox LegendsAces_Text_Voice, MSGBOX_DEFAULT
    waitmoncry
    return

LegendsAces_Text_Voice:
    .string "{STR_VAR_1}$"

LegendsAces_Route103::
    lockall
    faceplayer
    call LegendsAces_Greeting
    goto LegendsArc_Route103Meeting

LegendsAces_PowerPlant::
    lockall
    faceplayer
    call LegendsAces_Greeting
    goto PowerPlantRift_Wally

LegendsAces_Mauville::
    lockall
    faceplayer
    call LegendsAces_Greeting
    goto MauvilleRift_Wally

LegendsAces_Mewtwo::
    lockall
    faceplayer
    call LegendsAces_Greeting
    goto LegendsAshes_TwoGiovannis
