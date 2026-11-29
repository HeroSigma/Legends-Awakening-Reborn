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
#include "window.h"
#include "gpu_regs.h"
#include "menu.h"
#include "battle_interface.h"
#include "text.h"
#include "string_util.h"
#include "battle_scripts.h"
#include "constants/battle_string_ids.h"
#include "constants/battle_partner.h"
#include "constants/moves.h"
#include "constants/trainers.h"

static EWRAM_DATA bool8 sTrial = FALSE;
static EWRAM_DATA u16 sPreviousPartner = 0;
static EWRAM_DATA bool8 sBossActivated = FALSE;
static EWRAM_DATA bool8 sRedPermission = FALSE;
static EWRAM_DATA u8 sShields = 0;
static EWRAM_DATA u8 sPhases = 0;
static EWRAM_DATA u8 sPending = 0;
static EWRAM_DATA u8 sHud = 0;
static EWRAM_DATA u16 sHudValue = 0;
static EWRAM_DATA u16 sLastShieldAction = 0;
static EWRAM_DATA u16 sShieldedAction = 0;
static EWRAM_DATA u16 sSuppressedTurn = 0;
static EWRAM_DATA u8 sSavedScriptBattler = 0;
extern const u8 BattleScript_LegendsRaidBoss[];
extern const u8 BattleScript_LegendsRaidShield[];
extern const u8 BattleScript_LegendsRaidBroken[];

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
    sRedPermission = FALSE;
    sShields = sPhases = sPending = 0;
    sHud = WINDOW_NONE;
    sHudValue = sLastShieldAction = sShieldedAction = sSuppressedTurn = 0xFFFF;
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
    gBattlerAttacker = gBattlerTarget = B_BATTLER_1;
    gBattleScripting.battler = B_BATTLER_1;
    ActivateDynamax(B_BATTLER_1);
    gBattlescriptCurrInstr = BattleScript_LegendsRaidBoss;
    // Keep the boss in Dynamax until battle end; player duration is unchanged.
    gBattleStruct->dynamax.dynamaxTurns[B_BATTLER_1] = 0;
    return TRUE;
}

// Give the player the decision first. The partner is permitted only after
// both actions are confirmed and the player did not select Dynamax.
bool32 LegendsRaid_CanDynamax(u32 battler)
{
    return battler == B_BATTLER_0 || (battler == B_BATTLER_2 && sRedPermission);
}

void LegendsRaid_PrepareTeamDynamax(void)
{
    if (!sTrial || sRedPermission || HasTrainerUsedGimmick(B_BATTLER_0, GIMMICK_DYNAMAX)
        || !IsBattlerAlive(B_BATTLER_2)) return;
    if ((gBattleStruct->gimmick.toActivate & (1 << B_BATTLER_0))
        && gBattleStruct->gimmick.usableGimmick[B_BATTLER_0] == GIMMICK_DYNAMAX) return;
    sRedPermission = TRUE;
    if (CanDynamax(B_BATTLER_2))
    {
        gBattleStruct->gimmick.usableGimmick[B_BATTLER_2] = GIMMICK_DYNAMAX;
        gBattleStruct->gimmick.toActivate |= 1 << B_BATTLER_2;
    }
}

u32 LegendsRaid_HPMultiplier(const struct Pokemon *mon)
{
    return sTrial && mon == &gParties[B_TRAINER_OPPONENT_A][0] ? 3 : 1;
}

static u32 NextShieldHP(void)
{
    return gBattleMons[B_BATTLER_1].maxHP * (sPhases == 0 ? 2 : 1) / 3;
}

s32 LegendsRaid_AdjustDamage(u32 attacker, u32 target, u32 move, s32 damage)
{
    if (!sTrial || target != B_BATTLER_1 || damage <= 0) return damage;
    if (sShields) damage = min(max(1, damage / 10), gBattleMons[target].hp > 0 ? gBattleMons[target].hp - 1 : 0);
    // Stop at each unspent barrier threshold, including OHKO/fixed damage.
    if (!sShields && sPhases < 2 && gBattleMons[target].hp > NextShieldHP())
        damage = min(damage, gBattleMons[target].hp - NextShieldHP());
    return damage;
}

bool32 LegendsRaid_BlockStatus(u32 attacker, u32 target, u32 move)
{
    return sTrial && sShields && target == B_BATTLER_1 && attacker != target
        && GetMoveCategory(move) == DAMAGE_CATEGORY_STATUS;
}

void LegendsRaid_AfterHit(u32 attacker, u32 target, u32 move, u32 hpBefore)
{
    if (!sTrial || target != B_BATTLER_1 || hpBefore < gBattleMons[target].hp) return;
    if (hpBefore == gBattleMons[target].hp
        && !(sShields && hpBefore == 1 && !(attacker & BIT_SIDE)
             && GetMoveCategory(move) != DAMAGE_CATEGORY_STATUS)) return;
    u16 action = gBattleTurnCounter * MAX_BATTLERS_COUNT + gCurrentTurnActionNumber;
    if (sShields) sShieldedAction = action;
    if (sShields && action != sLastShieldAction)
    {
        u32 removed = IsMaxMove(move) ? 2 : 1;
        sShields = sShields > removed ? sShields - removed : 0;
        sLastShieldAction = action;
        if (!sShields)
        {
            for (u32 stat = STAT_DEF; stat <= STAT_SPDEF; stat++)
                if (stat == STAT_DEF || stat == STAT_SPDEF)
                    gBattleMons[target].statStages[stat] = max(MIN_STAT_STAGE, (s32)gBattleMons[target].statStages[stat] - 2);
            sPending |= 2;
        }
    }
    if (!sShields && sPhases < 2 && gBattleMons[target].hp <= NextShieldHP())
    {
        sPhases++;
        sShields = 3;
        sLastShieldAction = action;
        sPending |= 1;
    }
    sHudValue = 0xFFFF;
}

bool32 LegendsRaid_TryMessage(void)
{
    if (!sTrial || !sPending || gBattleControllerExecFlags) return FALSE;
    const u8 *script;
    sSavedScriptBattler = gBattleScripting.battler;
    if (sPending & 2)
    {
        sPending &= ~2;
        gBattleScripting.battler = B_BATTLER_1;
        u32 hp = gBattleMons[B_BATTLER_1].hp;
        u32 chip = hp > 1 ? min(gBattleMons[B_BATTLER_1].maxHP / 10, hp - 1) : 0;
        chip = LegendsRaid_AdjustDamage(B_BATTLER_0, B_BATTLER_1, MOVE_NONE, chip);
        gBattleStruct->passiveHpUpdate[B_BATTLER_1] = chip;
        script = BattleScript_LegendsRaidBroken;
    }
    else
    {
        sPending &= ~1;
        gBattleMons[B_BATTLER_1].status1 = 0;
        u32 status = 0;
        SetMonData(GetBattlerMon(B_BATTLER_1), MON_DATA_STATUS, &status);
        for (u32 stat=STAT_ATK; stat<NUM_BATTLE_STATS; stat++)
        {
            if (gBattleMons[B_BATTLER_1].statStages[stat] < DEFAULT_STAT_STAGE)
                gBattleMons[B_BATTLER_1].statStages[stat] = DEFAULT_STAT_STAGE;
            for (u32 battler=0; battler<MAX_BATTLERS_COUNT; battler+=2)
                gBattleMons[battler].statStages[stat] = DEFAULT_STAT_STAGE;
        }
        sSuppressedTurn = gBattleTurnCounter;
        UpdateHealthboxAttribute(gHealthboxSpriteIds[B_BATTLER_1], GetBattlerMon(B_BATTLER_1), HEALTHBOX_STATUS_ICON);
        script = BattleScript_LegendsRaidShield;
    }
    BattleScriptPushCursorAndCallback(script);
    return TRUE;
}

void LegendsRaid_UpdateHud(void)
{
    if (!sTrial) return;
    if (sHud == WINDOW_NONE || GetWindowAttribute(sHud, WINDOW_TILE_DATA) == 0
        || GetWindowAttribute(sHud, WINDOW_BASE_BLOCK) != 0x3e0)
    {
        const struct WindowTemplate w = {.bg=0,.tilemapLeft=1,.tilemapTop=6,.width=12,.height=2,.paletteNum=0,.baseBlock=0x3e0};
        sHud = AddWindow(&w);
        sHudValue = 0xFFFF;
    }
    if (sHud == WINDOW_NONE) return;
    // Battle command/move menus scroll BG0 to alternate tilemap pages.
    // Keep the boss HUD in the same screen position on every page.
    u32 top = ((GetGpuReg(REG_OFFSET_BG0VOFS) / 8) + 6) & 63;
    if (GetWindowAttribute(sHud, WINDOW_TILEMAP_TOP) != top)
    {
        ClearWindowTilemap(sHud);
        SetWindowAttribute(sHud, WINDOW_TILEMAP_TOP, top);
    }
    u16 value = sShields | (sPhases << 4);
    if (value == sHudValue)
    {
        PutWindowTilemap(sHud);
        CopyWindowToVram(sHud, COPYWIN_MAP);
        return;
    }
    sHudValue = value;
    FillWindowPixelBuffer(sHud, PIXEL_FILL(0));
    const u8 colors[] = {0, 1, 2};
    AddTextPrinterParameterized3(sHud, FONT_SMALL, 0, 0, colors, TEXT_SKIP_DRAW,
        sShields ? COMPOUND_STRING("BARRIER") : COMPOUND_STRING("RAID BOSS"));
    for (u32 i=0; i<sShields; i++)
        FillWindowPixelRect(sHud, PIXEL_FILL(1), i*10, 11, 7, 4);
    PutWindowTilemap(sHud);
    CopyWindowToVram(sHud, COPYWIN_FULL);
}

void LegendsRaid_AfterChip(void)
{
    if (sTrial && !sShields && sPhases < 2 && gBattleMons[B_BATTLER_1].hp <= NextShieldHP())
    {
        sPhases++;
        sShields = 3;
        sPending |= 1;
        sLastShieldAction = gBattleTurnCounter * MAX_BATTLERS_COUNT + gCurrentTurnActionNumber;
        sHudValue = 0xFFFF;
    }
}

bool32 LegendsRaid_BlockSecondary(u32 target)
{
    u16 action = gBattleTurnCounter * MAX_BATTLERS_COUNT + gCurrentTurnActionNumber;
    return sTrial && target == B_BATTLER_1 && (sShields || sShieldedAction == action);
}

bool32 LegendsRaid_AbilitySuppressed(u32 battler, u32 ability)
{
    return sTrial && sSuppressedTurn == gBattleTurnCounter && !(battler & BIT_SIDE)
        && gAbilitiesInfo[ability].breakable && !gAbilitiesInfo[ability].cantBeSuppressed;
}

void LegendsRaid_RestoreScriptBattler(void)
{
    gBattleScripting.battler = sSavedScriptBattler;
}
