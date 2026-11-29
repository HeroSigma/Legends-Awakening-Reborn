#include "global.h"
#include "legends_grottos.h"
#include "legends_sos.h"
#include "secret_base.h"
#include "event_data.h"
#include "item.h"
#include "string_util.h"
#include "caps.h"
#include "constants/items.h"
#include "constants/species.h"
#include "constants/flags.h"
#include "constants/vars.h"
#include "constants/maps.h"
#include "constants/secret_bases.h"

struct GrottoSite {u8 base; u16 crystal, guardian, ally; bool8 league;};
#include "data/legends_grottos.h"
#define NO_SITE ARRAY_COUNT(sGrottos)
#define CRYSTAL_SITES 35
static const u8 sInteriorMaps[] = {
    MAP_NUM(MAP_SECRET_BASE_RED_CAVE1),
    MAP_NUM(MAP_SECRET_BASE_RED_CAVE2),
    MAP_NUM(MAP_SECRET_BASE_RED_CAVE3),
    MAP_NUM(MAP_SECRET_BASE_RED_CAVE4),
    MAP_NUM(MAP_SECRET_BASE_BROWN_CAVE1),
    MAP_NUM(MAP_SECRET_BASE_BROWN_CAVE2),
    MAP_NUM(MAP_SECRET_BASE_BROWN_CAVE3),
    MAP_NUM(MAP_SECRET_BASE_BROWN_CAVE4),
    MAP_NUM(MAP_SECRET_BASE_BLUE_CAVE1),
    MAP_NUM(MAP_SECRET_BASE_BLUE_CAVE2),
    MAP_NUM(MAP_SECRET_BASE_BLUE_CAVE3),
    MAP_NUM(MAP_SECRET_BASE_BLUE_CAVE4),
    MAP_NUM(MAP_SECRET_BASE_YELLOW_CAVE1),
    MAP_NUM(MAP_SECRET_BASE_YELLOW_CAVE2),
    MAP_NUM(MAP_SECRET_BASE_YELLOW_CAVE3),
    MAP_NUM(MAP_SECRET_BASE_YELLOW_CAVE4),
    MAP_NUM(MAP_SECRET_BASE_TREE1),
    MAP_NUM(MAP_SECRET_BASE_TREE2),
    MAP_NUM(MAP_SECRET_BASE_TREE3),
    MAP_NUM(MAP_SECRET_BASE_TREE4),
    MAP_NUM(MAP_SECRET_BASE_SHRUB1),
    MAP_NUM(MAP_SECRET_BASE_SHRUB2),
    MAP_NUM(MAP_SECRET_BASE_SHRUB3),
    MAP_NUM(MAP_SECRET_BASE_SHRUB4),
};

static const u16 sWonVars[] = {VAR_LA_GROTTO_WON_0, VAR_LA_GROTTO_WON_1, VAR_LA_GROTTO_WON_2};
static const u16 sClaimVars[] = {VAR_LA_GROTTO_CLAIM_0, VAR_LA_GROTTO_CLAIM_1, VAR_LA_GROTTO_CLAIM_2};
static const u16 sDailyVars[] = {VAR_LA_GROTTO_DAILY_0, VAR_LA_GROTTO_DAILY_1, VAR_LA_GROTTO_DAILY_2, VAR_LA_GROTTO_DAILY_3, VAR_LA_GROTTO_DAILY_4};
static const u16 sSupplies[] = {ITEM_HYPER_POTION, ITEM_FULL_HEAL, ITEM_REVIVE, ITEM_MAX_REPEL,
    ITEM_ULTRA_BALL, ITEM_HEART_SCALE, ITEM_PP_UP, ITEM_RARE_CANDY, ITEM_BOTTLE_CAP};
static u32 FindSite(u32 base)
{
    for (u32 i = 0; i < NO_SITE; i++)
        if (sGrottos[i].base == base) return i;
    return NO_SITE;
}
static bool32 Receipt(const u16 *vars, u32 site) {return (VarGet(vars[site / 16]) & (1 << (site % 16))) != 0;}
static void SetReceipt(const u16 *vars, u32 site) {VarSet(vars[site / 16], VarGet(vars[site / 16]) | (1 << (site % 16)));}
bool32 LegendsGrottos_IsEntrance(u32 base) {return FindSite(base) < NO_SITE;}
u32 LegendsGrottos_CurrentSite(void)
{
    if (!CurMapIsSecretBase()) return NO_SITE;
    u32 site = FindSite(VarGet(VAR_LA_GROTTO_CURRENT));
    // Do not let a stale entrance identity select another interior's reward.
    if (site < NO_SITE && sInteriorMaps[sGrottos[site].base / 10] == gSaveBlock1Ptr->location.mapNum)
        return site;
    return NO_SITE;
}
static u32 Supply(u32 site)
{
    // Independent of battle RNG; leaving/reloading cannot reroll today's item.
    u32 seed = gSaveBlock1Ptr->dailySeed ^ (0x9E3779B9u * (site + 1));
    seed ^= seed >> 16;
    return sSupplies[seed % ARRAY_COUNT(sSupplies)];
}
// 0 locked/empty, 1 Totem, 2 pending crystal, 3 daily supplies, 4 League seal.
static u32 State(u32 site)
{
    if (site >= NO_SITE || !FlagGet(FLAG_RECEIVED_SECRET_POWER)) return 0;
    if (sGrottos[site].league && !FlagGet(FLAG_SYS_GAME_CLEAR)) return 4;
    if (site < CRYSTAL_SITES && !Receipt(sClaimVars, site))
        return Receipt(sWonVars, site) ? 2 : 1;
    return Receipt(sDailyVars, site) ? 0 : 3;
}
void LegendsGrottos_CheckEntrance(void)
{
    gSpecialVar_Result = LegendsGrottos_IsEntrance(gSpecialVar_0x8004) && FlagGet(FLAG_RECEIVED_SECRET_POWER);
}
void LegendsGrottos_Enter(void)
{
    if (!LegendsGrottos_IsEntrance(gSpecialVar_0x8004) || !FlagGet(FLAG_RECEIVED_SECRET_POWER)) return;
    VarSet(VAR_LA_GROTTO_CURRENT, gSpecialVar_0x8004);
    SetCurSecretBaseId();
    VarSet(VAR_INIT_SECRET_BASE, 1);
    VarSet(VAR_SECRET_BASE_INITIALIZED, 1);
    EnterSecretBase();
}
void LegendsGrottos_Prepare(void)
{
    // Recover older saves made inside a former Secret Base without deleting it.
    if (LegendsGrottos_CurrentSite() >= NO_SITE && CurMapIsSecretBase())
    {
        u32 old = VarGet(VAR_CURRENT_SECRET_BASE);
        if (old < SECRET_BASES_COUNT)
        {
            u32 base = gSaveBlock1Ptr->secretBases[old].secretBaseId;
            if (LegendsGrottos_IsEntrance(base)) VarSet(VAR_LA_GROTTO_CURRENT, base);
        }
    }
    if (State(LegendsGrottos_CurrentSite())) FlagClear(FLAG_TEMP_12);
    else FlagSet(FLAG_TEMP_12);
}
void LegendsGrottos_CheckItem(void)
{
    u32 site = LegendsGrottos_CurrentSite();
    gSpecialVar_Result = State(site);
    if (site < NO_SITE) CopyItemName(site < CRYSTAL_SITES && !Receipt(sClaimVars, site) ? sGrottos[site].crystal : Supply(site), gStringVar1);
}
void LegendsGrottos_StartBattle(void)
{
    u32 site = LegendsGrottos_CurrentSite();
    gSpecialVar_Result = 0;
    if (State(site) != 1) return;
    u32 cap = GetCurrentLevelCap();
    u32 level = cap > 5 ? cap - 5 : cap;
    gSpecialVar_Result = LegendsSOS_StartGrotto(site, sGrottos[site].guardian, sGrottos[site].ally, level);
}
void LegendsGrottos_GuardianWon(u32 site)
{
    if (site < CRYSTAL_SITES && site == LegendsGrottos_CurrentSite() && State(site) == 1)
        SetReceipt(sWonVars, site);
}
void LegendsGrottos_ClaimRing(void)
{
    gSpecialVar_Result = 0;
    u32 site = LegendsGrottos_CurrentSite();
    if (site >= CRYSTAL_SITES || !Receipt(sWonVars, site) || CheckBagHasItem(ITEM_Z_POWER_RING, 1)) return;
    gSpecialVar_Result = AddBagItem(ITEM_Z_POWER_RING, 1) ? 1 : 2;
}
void LegendsGrottos_Claim(void)
{
    u32 site = LegendsGrottos_CurrentSite(), state = State(site);
    gSpecialVar_Result = 0;
    if (state != 2 && state != 3) return;
    // Ring first, with the crystal left pending if either inventory award fails.
    if (state == 2 && !CheckBagHasItem(ITEM_Z_POWER_RING, 1)) {gSpecialVar_Result = 2; return;}
    u32 item = state == 2 ? sGrottos[site].crystal : Supply(site);
    if ((state != 2 || !CheckBagHasItem(item, 1)) && !AddBagItem(item, 1)) {gSpecialVar_Result = 2; return;}
    if (state == 2) SetReceipt(sClaimVars, site);
    SetReceipt(sDailyVars, site);
    CopyItemName(item, gStringVar1);
    gSpecialVar_Result = 1;
}
void LegendsGrottos_ResetDaily(void)
{
    for (u32 i = 0; i < ARRAY_COUNT(sDailyVars); i++) VarSet(sDailyVars[i], 0);
}
