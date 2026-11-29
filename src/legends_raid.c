#include "global.h"
#include "legends_raid.h"
#include "legends_sos.h"
#include "battle.h"
#include "battle_setup.h"
#include "battle_controllers.h"
#include "battle_gimmick.h"
#include "battle_dynamax.h"
#include "battle_util.h"
#include "event_data.h"
#include "load_save.h"
#include "main.h"
#include "overworld.h"
#include "pokemon.h"
#include "constants/battle_partner.h"
#include "constants/moves.h"
#include "constants/trainers.h"

static EWRAM_DATA bool8 sTrial = FALSE;
static EWRAM_DATA u16 sPreviousPartner = 0;
static EWRAM_DATA bool8 sBossActivated = FALSE;

bool32 LegendsRaid_IsTrial(void) { return sTrial; }

static void EndTrial(void)
{
    gSpecialVar_Result = gBattleOutcome;
    LoadPlayerParty();
    ZeroPartyMons(gParties[B_TRAINER_PARTNER]);
    gPartiesCount[B_TRAINER_PARTNER] = 0;
    gPartnerTrainerId = sPreviousPartner;
    sTrial = FALSE;
    SetMainCallback2(CB2_ReturnToFieldContinueScriptPlayMapMusic);
}

void LegendsRaid_StartTrial(void)
{
    u32 ready = 0;
    gSpecialVar_Result = 0;
    if (sTrial || gMain.inBattle || LegendsSOS_IsActive()) return;
    for (u32 i = 0; i < PARTY_SIZE; i++)
        if (IsValidForBattle(&gParties[B_TRAINER_PLAYER][i])) ready++;
    if (!ready) return;
    SavePlayerParty();
    sPreviousPartner = gPartnerTrainerId;
    sTrial = TRUE;
    sBossActivated = FALSE;
    gPartnerTrainerId = TRAINER_PARTNER(PARTNER_LA_RED_FRESH_START);
    ZeroPartyMons(gParties[B_TRAINER_PARTNER]);
    CreateRandomMonWithIVs(&gParties[B_TRAINER_PARTNER][0], SPECIES_PIKACHU, 20, 31);
    u32 shiny = TRUE;
    SetMonData(&gParties[B_TRAINER_PARTNER][0], MON_DATA_IS_SHINY, &shiny);
    SetMonMoveSlot(&gParties[B_TRAINER_PARTNER][0], MOVE_THUNDER_SHOCK, 0);
    SetMonMoveSlot(&gParties[B_TRAINER_PARTNER][0], MOVE_QUICK_ATTACK, 1);
    SetMonMoveSlot(&gParties[B_TRAINER_PARTNER][0], MOVE_THUNDER_WAVE, 2);
    SetMonMoveSlot(&gParties[B_TRAINER_PARTNER][0], MOVE_PROTECT, 3);
    gPartiesCount[B_TRAINER_PARTNER] = 1;
    ZeroEnemyPartyMons();
    CreateRandomMonWithIVs(&gParties[B_TRAINER_OPPONENT_A][0], SPECIES_DREDNAW, 20, 31);
    u32 dynamaxLevel = 10;
    SetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_DYNAMAX_LEVEL, &dynamaxLevel);
    SetMonMoveSlot(&gParties[B_TRAINER_OPPONENT_A][0], MOVE_WATER_GUN, 0);
    SetMonMoveSlot(&gParties[B_TRAINER_OPPONENT_A][0], MOVE_BITE, 1);
    SetMonMoveSlot(&gParties[B_TRAINER_OPPONENT_A][0], MOVE_ROCK_TOMB, 2);
    SetMonMoveSlot(&gParties[B_TRAINER_OPPONENT_A][0], MOVE_PROTECT, 3);
    BattleSetup_StartRaidTrial();
    gMain.savedCallback = EndTrial;
    gSpecialVar_Result = 1;
}

bool32 LegendsRaid_TryActivateBoss(void)
{
    if (!sTrial || sBossActivated) return FALSE;
    sBossActivated = TRUE;
    ActivateDynamax(B_BATTLER_1);
    // Keep the raid boss enlarged until battle end; player Dynamax is unchanged.
    gBattleStruct->dynamax.dynamaxTurns[B_BATTLER_1] = 0;
    return TRUE;
}
