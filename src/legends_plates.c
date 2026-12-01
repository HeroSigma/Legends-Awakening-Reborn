#include "global.h"
#include "legends_plates.h"
#include "legends_quests.h"
#include "rift_tracker.h"
#include "event_data.h"
#include "item.h"
#include "item_menu.h"
#include "pokemon.h"
#include "battle.h"
#include "string_util.h"
#include "text.h"
#include "constants/flags.h"
#include "constants/maps.h"
#include "constants/event_objects.h"
#include "constants/vars.h"

static const struct { u16 item; const u8 *text; } sEngravings[] = {
    {ITEM_FLAME_PLATE, COMPOUND_STRING("The power of defeated giants\ninfuses this Plate.")},
    {ITEM_SPLASH_PLATE, COMPOUND_STRING("The rightful bearer of a Plate\ndraws from the Plate it holds.")},
    {ITEM_ZAP_PLATE, COMPOUND_STRING("The third being raged, raining\ndown bolts of anger.")},
    {ITEM_MEADOW_PLATE, COMPOUND_STRING("The powers of Plates are shared\namong Pokémon.")},
    {ITEM_ICICLE_PLATE, COMPOUND_STRING("Two beings of time and space set\nfree from the Original One.")},
    {ITEM_FIST_PLATE, COMPOUND_STRING("The rift is born of disorder on\nthe other side of this world.")},
    {ITEM_TOXIC_PLATE, COMPOUND_STRING("The rules of time and space\nchange within the opposite\pworld.")},
    {ITEM_EARTH_PLATE, COMPOUND_STRING("When the universe was created,\nits shards became this Plate.")},
    {ITEM_SKY_PLATE, COMPOUND_STRING("The being poured the remains of\nits power into stone and buried\pit deep.")},
    {ITEM_MIND_PLATE, COMPOUND_STRING("The Original One breathed alone\nbefore the universe came.")},
    {ITEM_INSECT_PLATE, COMPOUND_STRING("Where all creation was born,\nthat is the being's place of\porigin.")},
    {ITEM_STONE_PLATE, COMPOUND_STRING("It gathers power from the\nPlates, listening for the\pflute's song.")},
    {ITEM_SPOOKY_PLATE, COMPOUND_STRING("The other side of this world was\ngiven by the Original One to its\praging third.")},
    {ITEM_DRACO_PLATE, COMPOUND_STRING("Three beings were born to bind\ntime and space.")},
    {ITEM_DREAD_PLATE, COMPOUND_STRING("Two make matter and three make\nspirit, shaping the world.")},
    {ITEM_IRON_PLATE, COMPOUND_STRING("That which fills the other side\nof the world can shape the rage\pand mold it.")},
    {ITEM_PIXIE_PLATE, COMPOUND_STRING("The Original One is in all\nthings. The Original One is\pnowhere at all.")},
    {ITEM_BLANK_PLATE, COMPOUND_STRING("Three beings whose power can\nhold both time and space fixed.")},
    {ITEM_LEGEND_PLATE, COMPOUND_STRING("From all creations, over all\ncreations, does the Original One\pwatch over all.")},
};

const u8 *LegendsPlates_GetEngraving(u32 item)
{
    for (u32 i = 0; i < ARRAY_COUNT(sEngravings); i++)
        if (sEngravings[i].item == item) return sEngravings[i].text;
    return COMPOUND_STRING("");
}

static const u16 sPlateItems[LEGENDS_PLATE_COUNT] = {
    ITEM_FLAME_PLATE,
    ITEM_SPLASH_PLATE,
    ITEM_ZAP_PLATE,
    ITEM_MEADOW_PLATE,
    ITEM_ICICLE_PLATE,
    ITEM_FIST_PLATE,
    ITEM_TOXIC_PLATE,
    ITEM_EARTH_PLATE,
    ITEM_SKY_PLATE,
    ITEM_MIND_PLATE,
    ITEM_INSECT_PLATE,
    ITEM_STONE_PLATE,
    ITEM_SPOOKY_PLATE,
    ITEM_DRACO_PLATE,
    ITEM_DREAD_PLATE,
    ITEM_IRON_PLATE,
    ITEM_PIXIE_PLATE,
};
static const struct LegendsQuest sPlateQuests[LEGENDS_PLATE_COUNT + 1] = {
    {COMPOUND_STRING("The Silent Plate"), COMPOUND_STRING("Professor Birch"),
     COMPOUND_STRING("Birch's Lab / resonance leads"), COMPOUND_STRING("Legend Plate awakening"),
     COMPOUND_STRING("Awaken all 17 resonances.\nReturn the Blank Plate to Birch."),
     OBJ_EVENT_GFX_LA_ROSTER_BIRCH, MAP_LITTLEROOT_TOWN_PROFESSOR_BIRCHS_LAB, 0, 0},
    {COMPOUND_STRING("Flame Resonance"), COMPOUND_STRING("Ninetales"),
     COMPOUND_STRING("Fiery Path, Hoenn."), COMPOUND_STRING("Flame Plate resonance"),
     COMPOUND_STRING("Follow the awakened resonance.\nOvercome its guardian."),
     OBJ_EVENT_GFX_SPECIES(NINETALES), MAP_FIERY_PATH, 0, ITEM_FLAME_PLATE},
    {COMPOUND_STRING("Splash Resonance"), COMPOUND_STRING("Milotic"),
     COMPOUND_STRING("Route 119, Hoenn."), COMPOUND_STRING("Splash Plate resonance"),
     COMPOUND_STRING("Follow the awakened resonance.\nOvercome its guardian."),
     OBJ_EVENT_GFX_SPECIES(MILOTIC), MAP_ROUTE119, 0, ITEM_SPLASH_PLATE},
    {COMPOUND_STRING("Zap Resonance"), COMPOUND_STRING("Ampharos"),
     COMPOUND_STRING("New Mauville, Hoenn."), COMPOUND_STRING("Zap Plate resonance"),
     COMPOUND_STRING("Follow the awakened resonance.\nOvercome its guardian."),
     OBJ_EVENT_GFX_SPECIES(AMPHAROS), MAP_NEW_MAUVILLE_INSIDE, 0, ITEM_ZAP_PLATE},
    {COMPOUND_STRING("Meadow Resonance"), COMPOUND_STRING("Breloom"),
     COMPOUND_STRING("Petalburg Woods, Hoenn."), COMPOUND_STRING("Meadow Plate resonance"),
     COMPOUND_STRING("Follow the awakened resonance.\nOvercome its guardian."),
     OBJ_EVENT_GFX_SPECIES(BRELOOM), MAP_PETALBURG_WOODS, 0, ITEM_MEADOW_PLATE},
    {COMPOUND_STRING("Icicle Resonance"), COMPOUND_STRING("Froslass"),
     COMPOUND_STRING("Shoal Cave, Hoenn."), COMPOUND_STRING("Icicle Plate resonance"),
     COMPOUND_STRING("Follow the awakened resonance.\nOvercome its guardian."),
     OBJ_EVENT_GFX_SPECIES(FROSLASS), MAP_SHOAL_CAVE_LOW_TIDE_ICE_ROOM, 0, ITEM_ICICLE_PLATE},
    {COMPOUND_STRING("Fist Resonance"), COMPOUND_STRING("Hariyama"),
     COMPOUND_STRING("Granite Cave, Hoenn."), COMPOUND_STRING("Fist Plate resonance"),
     COMPOUND_STRING("Follow the awakened resonance.\nOvercome its guardian."),
     OBJ_EVENT_GFX_SPECIES(HARIYAMA), MAP_GRANITE_CAVE_B2F, 0, ITEM_FIST_PLATE},
    {COMPOUND_STRING("Toxic Resonance"), COMPOUND_STRING("Crobat"),
     COMPOUND_STRING("Meteor Falls, Hoenn."), COMPOUND_STRING("Toxic Plate resonance"),
     COMPOUND_STRING("Follow the awakened resonance.\nOvercome its guardian."),
     OBJ_EVENT_GFX_SPECIES(CROBAT), MAP_METEOR_FALLS_1F_1R, 0, ITEM_TOXIC_PLATE},
    {COMPOUND_STRING("Earth Resonance"), COMPOUND_STRING("Claydol"),
     COMPOUND_STRING("Route 111, Hoenn."), COMPOUND_STRING("Earth Plate resonance"),
     COMPOUND_STRING("Follow the awakened resonance.\nOvercome its guardian."),
     OBJ_EVENT_GFX_SPECIES(CLAYDOL), MAP_ROUTE111, 0, ITEM_EARTH_PLATE},
    {COMPOUND_STRING("Sky Resonance"), COMPOUND_STRING("Altaria"),
     COMPOUND_STRING("Route 114, Hoenn."), COMPOUND_STRING("Sky Plate resonance"),
     COMPOUND_STRING("Follow the awakened resonance.\nOvercome its guardian."),
     OBJ_EVENT_GFX_SPECIES(ALTARIA), MAP_ROUTE114, 0, ITEM_SKY_PLATE},
    {COMPOUND_STRING("Mind Resonance"), COMPOUND_STRING("Xatu"),
     COMPOUND_STRING("Lake Valor, Sinnoh."), COMPOUND_STRING("Mind Plate resonance"),
     COMPOUND_STRING("Follow the awakened resonance.\nOvercome its guardian."),
     OBJ_EVENT_GFX_SPECIES(XATU), MAP_HYPERSINNOH_36_44_LAKE_VALOR, 0, ITEM_MIND_PLATE},
    {COMPOUND_STRING("Insect Resonance"), COMPOUND_STRING("Leavanny"),
     COMPOUND_STRING("Eterna Forest, Sinnoh."), COMPOUND_STRING("Insect Plate resonance"),
     COMPOUND_STRING("Follow the awakened resonance.\nOvercome its guardian."),
     OBJ_EVENT_GFX_SPECIES(LEAVANNY), MAP_HYPERSINNOH_36_53_ETERNA_FOREST, 0, ITEM_INSECT_PLATE},
    {COMPOUND_STRING("Stone Resonance"), COMPOUND_STRING("Aggron"),
     COMPOUND_STRING("Granite Cave, Hoenn."), COMPOUND_STRING("Stone Plate resonance"),
     COMPOUND_STRING("Follow the awakened resonance.\nOvercome its guardian."),
     OBJ_EVENT_GFX_SPECIES(AGGRON), MAP_GRANITE_CAVE_1F, 0, ITEM_STONE_PLATE},
    {COMPOUND_STRING("Spooky Resonance"), COMPOUND_STRING("Dusknoir"),
     COMPOUND_STRING("Mt. Pyre, Hoenn."), COMPOUND_STRING("Spooky Plate resonance"),
     COMPOUND_STRING("Follow the awakened resonance.\nOvercome its guardian."),
     OBJ_EVENT_GFX_SPECIES(DUSKNOIR), MAP_MT_PYRE_3F, 0, ITEM_SPOOKY_PLATE},
    {COMPOUND_STRING("Draco Resonance"), COMPOUND_STRING("Flygon"),
     COMPOUND_STRING("Spear Pillar, Sinnoh."), COMPOUND_STRING("Draco Plate resonance"),
     COMPOUND_STRING("Follow the awakened resonance.\nOvercome its guardian."),
     OBJ_EVENT_GFX_SPECIES(FLYGON), MAP_HYPERSINNOH_35_11_SPEAR_PILLAR, 0, ITEM_DRACO_PLATE},
    {COMPOUND_STRING("Dread Resonance"), COMPOUND_STRING("Absol"),
     COMPOUND_STRING("Route 120, Hoenn."), COMPOUND_STRING("Dread Plate resonance"),
     COMPOUND_STRING("Follow the awakened resonance.\nOvercome its guardian."),
     OBJ_EVENT_GFX_SPECIES(ABSOL), MAP_ROUTE120, 0, ITEM_DREAD_PLATE},
    {COMPOUND_STRING("Iron Resonance"), COMPOUND_STRING("Magnezone"),
     COMPOUND_STRING("Fuego Ironworks, Sinnoh."), COMPOUND_STRING("Iron Plate resonance"),
     COMPOUND_STRING("Follow the awakened resonance.\nOvercome its guardian."),
     OBJ_EVENT_GFX_SPECIES(MAGNEZONE), MAP_HYPERSINNOH_37_52_FUEGO_IRONWORKS, 0, ITEM_IRON_PLATE},
    {COMPOUND_STRING("Pixie Resonance"), COMPOUND_STRING("Clefable"),
     COMPOUND_STRING("Meteor Falls, Hoenn."), COMPOUND_STRING("Pixie Plate resonance"),
     COMPOUND_STRING("Follow the awakened resonance.\nOvercome its guardian."),
     OBJ_EVENT_GFX_SPECIES(CLEFABLE), MAP_METEOR_FALLS_1F_2R, 0, ITEM_PIXIE_PLATE},
};
struct PlateSite { u16 map; u8 localId, level; bool8 postgame; const u8 *clue; };
#include "data/legends_plate_sites.h"
static const struct LegendsQuest sAudienceQuest = {
    COMPOUND_STRING("The Silent Plate"), COMPOUND_STRING("Legend Plate"),
    COMPOUND_STRING("Spear Pillar / Sinnoh"), COMPOUND_STRING("Arceus's answer"),
    COMPOUND_STRING("Follow the final resonance.\nReturn to Spear Pillar."),
    OBJ_EVENT_GFX_SPECIES(ARCEUS), MAP_HYPERSINNOH_35_11_SPEAR_PILLAR, 0, 0
};
static void EnsureNextLead(void);
static u32 CurrentGuardian(void);
#define ACTIVE(i) (FLAG_LA_PLATE_ACTIVE_BASE + (i))
#define WON(i) (FLAG_LA_PLATE_WON_BASE + (i))

u32 LegendsPlates_CountCompleted(void)
{
    u32 count = 0;
    for (u32 i = 0; i < LEGENDS_PLATE_COUNT; i++)
        if (FlagGet(WON(i)) && !FlagGet(ACTIVE(i))) count++;
    return count;
}
u32 LegendsPlates_QuestState(u32 quest)
{
    if (quest < LA_QUEST_PLATES || quest >= LA_QUEST_COUNT) return QUEST_LOCKED;
    if (quest == LA_QUEST_PLATES) {
        if (FlagGet(FLAG_LA_MET_ARCEUS)) return QUEST_CLAIMED;
        if (FlagGet(FLAG_LA_LEGEND_PLATE_AWAKENED)) return QUEST_ACTIVE;
        if (!FlagGet(FLAG_LA_BLANK_PLATE_RECEIVED)) return QUEST_LOCKED;
        return LegendsPlates_CountCompleted() == LEGENDS_PLATE_COUNT ? QUEST_REWARD_READY : QUEST_ACTIVE;
    }
    if (!FlagGet(FLAG_LA_BLANK_PLATE_RECEIVED)) return QUEST_LOCKED;
    u32 i = quest - LA_QUEST_PLATE_FIRST;
    if (FlagGet(WON(i))) return FlagGet(ACTIVE(i)) ? QUEST_REWARD_READY : QUEST_CLAIMED;
    return FlagGet(ACTIVE(i)) ? QUEST_ACTIVE : QUEST_LOCKED;
}
const struct LegendsQuest *LegendsPlates_QuestMetadata(u32 quest)
{
    if (quest == LA_QUEST_PLATES && FlagGet(FLAG_LA_LEGEND_PLATE_AWAKENED)) return &sAudienceQuest;
    return quest >= LA_QUEST_PLATES && quest < LA_QUEST_COUNT ? &sPlateQuests[quest - LA_QUEST_PLATES] : NULL;
}
bool32 LegendsPlates_Activate(u32 index)
{
    if (index >= LEGENDS_PLATE_COUNT || !FlagGet(FLAG_LA_BLANK_PLATE_RECEIVED)
        || FlagGet(WON(index))) return FALSE;
    FlagSet(ACTIVE(index));
    return TRUE;
}
// Called only by a scripted guardian's battle-return handler. Ordinary
// wild/trainer battles do not invoke this, and capture/flee/loss cannot complete it.
bool32 LegendsPlates_GuardianWon(u32 index)
{
    if (index >= LEGENDS_PLATE_COUNT || gBattleOutcome != B_OUTCOME_WON
        || LegendsPlates_QuestState(LA_QUEST_PLATE_FIRST + index) != QUEST_ACTIVE) return FALSE;
    FlagSet(WON(index));
    return TRUE;
}
// The won bit is recorded before inventory delivery. A full Bag leaves reward
// ready, so the guardian need not be defeated again; only successful delivery
// clears ACTIVE and marks the resonance collected. Existing Plates confer no win.
u32 LegendsPlates_ClaimGuardian(u32 index)
{
    if (index >= LEGENDS_PLATE_COUNT
        || LegendsPlates_QuestState(LA_QUEST_PLATE_FIRST + index) != QUEST_REWARD_READY) return 0;
    if (!CheckBagHasItem(sPlateItems[index], 1) && !AddBagItem(sPlateItems[index], 1)) return 2;
    FlagClear(ACTIVE(index));
    EnsureNextLead();
    return 1;
}
u32 LegendsPlates_StartResearch(void)
{
    if (!RiftTracker_IsActive() || FlagGet(FLAG_LA_BLANK_PLATE_RECEIVED)) return 0;
    if (!CheckBagHasItem(ITEM_BLANK_PLATE, 1) && !AddBagItem(ITEM_BLANK_PLATE, 1)) return 2;
    FlagSet(FLAG_LA_BLANK_PLATE_RECEIVED);
    return 1;
}
u32 LegendsPlates_TryAwaken(void)
{
    if (!FlagGet(FLAG_LA_BLANK_PLATE_RECEIVED) || FlagGet(FLAG_LA_LEGEND_PLATE_AWAKENED)
        || LegendsPlates_CountCompleted() != LEGENDS_PLATE_COUNT
        || gSaveBlock1Ptr->location.mapGroup != MAP_GROUP(MAP_LITTLEROOT_TOWN_PROFESSOR_BIRCHS_LAB)
        || gSaveBlock1Ptr->location.mapNum != MAP_NUM(MAP_LITTLEROOT_TOWN_PROFESSOR_BIRCHS_LAB)
        || !CheckBagHasItem(ITEM_BLANK_PLATE, 1)) return 0;
    bool32 added = !CheckBagHasItem(ITEM_LEGEND_PLATE, 1);
    if (added && !AddBagItem(ITEM_LEGEND_PLATE, 1)) return 2;
    if (!RemoveBagItem(ITEM_BLANK_PLATE, CountTotalItemQuantityInBag(ITEM_BLANK_PLATE))) {
        if (added) RemoveBagItem(ITEM_LEGEND_PLATE, 1);
        return 2;
    }
    FlagSet(FLAG_LA_LEGEND_PLATE_AWAKENED);
    return 1;
}
void LegendsPlates_PrepareBirch(void)
{
    gSpecialVar_Result = 0;
    if (!RiftTracker_IsActive()) return;
    EnsureNextLead();
    if (!FlagGet(FLAG_LA_BLANK_PLATE_RECEIVED)) gSpecialVar_Result = 1;
    else if (LegendsPlates_QuestState(LA_QUEST_PLATE_FIRST + 3) == QUEST_LOCKED) gSpecialVar_Result = 3;
    else if (!FlagGet(FLAG_LA_LEGEND_PLATE_AWAKENED)
        && LegendsPlates_CountCompleted() == LEGENDS_PLATE_COUNT) gSpecialVar_Result = 2;
    else if (FlagGet(FLAG_LA_LEGEND_PLATE_AWAKENED) && !FlagGet(FLAG_LA_MET_ARCEUS)) gSpecialVar_Result = 4;
}
void LegendsPlates_BeginResearch(void) {gSpecialVar_Result = LegendsPlates_StartResearch();}
void LegendsPlates_Awaken(void) {gSpecialVar_Result = LegendsPlates_TryAwaken();}
// A successful delivery awakens only the next authored lead. Also catches up
// older saves which already collected Meadow, without replaying its battle.
static void EnsureNextLead(void)
{
    if (!FlagGet(FLAG_LA_BLANK_PLATE_RECEIVED)) return;
    for (u32 n = 0; n < ARRAY_COUNT(sLeadOrder); n++)
    {
        u32 i = sLeadOrder[n];
        if (FlagGet(WON(i)) && !FlagGet(ACTIVE(i))) continue;
        // Birch still supplies the first lead explicitly.
        if (i == 3 && !FlagGet(WON(i)) && !FlagGet(ACTIVE(i))) return;
        if (!FlagGet(WON(i))) FlagSet(ACTIVE(i));
        return;
    }
}
static u32 CurrentGuardian(void)
{
    u16 map = (gSaveBlock1Ptr->location.mapGroup << 8) | gSaveBlock1Ptr->location.mapNum;
    for (u32 i = 0; i < LEGENDS_PLATE_COUNT; i++)
        if (sPlateSites[i].map == map) return i;
    return LEGENDS_PLATE_COUNT;
}
void LegendsPlates_PrepareMap(void)
{
    EnsureNextLead();
    u32 i = CurrentGuardian();
    FlagSet(FLAG_TEMP_13);
    if (i < LEGENDS_PLATE_COUNT)
    {
        u32 state = LegendsPlates_QuestState(LA_QUEST_PLATE_FIRST + i);
        if ((state == QUEST_ACTIVE || state == QUEST_REWARD_READY)
            && (!sPlateSites[i].postgame || FlagGet(FLAG_SYS_GAME_CLEAR))) FlagClear(FLAG_TEMP_13);
    }
    if (i == 13)
    {
        FlagSet(FLAG_TEMP_14); // Arceus appears only during the audience scene.
        VarSet(VAR_TEMP_1, FlagGet(FLAG_LA_LEGEND_PLATE_AWAKENED) && !FlagGet(FLAG_LA_MET_ARCEUS));
    }
}
void LegendsPlates_CheckGuardian(void)
{
    u32 i = CurrentGuardian();
    gSpecialVar_Result = 0;
    if (i >= LEGENDS_PLATE_COUNT) return;
    gSpecialVar_0x8004 = i;
    gSpecialVar_0x8005 = sPlateSites[i].level;
    gSpecialVar_0x8006 = sPlateSites[i].localId;
    StringCopy(gStringVar1, GetItemName(sPlateItems[i]));
    if (sPlateSites[i].postgame && !FlagGet(FLAG_SYS_GAME_CLEAR)) return;
    gSpecialVar_Result = LegendsPlates_QuestState(LA_QUEST_PLATE_FIRST + i);
}
const u8 *LegendsPlates_GetSensingClue(void)
{
    EnsureNextLead();
    if (!FlagGet(FLAG_LA_BLANK_PLATE_RECEIVED))
        return COMPOUND_STRING("I should show this to Birch.");
    if (FlagGet(FLAG_LA_MET_ARCEUS))
        return COMPOUND_STRING("We will meet again...\nUntil then, I'll choose my own path.");
    if (FlagGet(FLAG_LA_LEGEND_PLATE_AWAKENED))
        return COMPOUND_STRING("One last call: Spear Pillar, Sinnoh.\nSomething is waiting on the dais.");
    if (LegendsPlates_CountCompleted() == LEGENDS_PLATE_COUNT)
        return COMPOUND_STRING("They're all answering me.\nI should return to Birch's Lab.");
    for (u32 n = 0; n < ARRAY_COUNT(sLeadOrder); n++)
    {
        u32 i = sLeadOrder[n];
        u32 state = LegendsPlates_QuestState(LA_QUEST_PLATE_FIRST + i);
        if (state == QUEST_ACTIVE || state == QUEST_REWARD_READY)
        {
            StringCopy(gStringVar4, COMPOUND_STRING("I sense another Plate here:\p"));
            StringAppend(gStringVar4, sPlateSites[i].clue);
            if (sPlateSites[i].postgame && !FlagGet(FLAG_SYS_GAME_CLEAR))
                StringAppend(gStringVar4, COMPOUND_STRING("\pI need to clear Hoenn's League\nbefore those rifts will let me pass."));
            return gStringVar4;
        }
    }
    return COMPOUND_STRING("The Plate is quiet.\nI should speak to Professor Birch.");
}
void LegendsPlates_CheckAudience(void)
{
    gSpecialVar_Result = CurrentGuardian() == 13
        && FlagGet(FLAG_LA_LEGEND_PLATE_AWAKENED) && !FlagGet(FLAG_LA_MET_ARCEUS);
}
void LegendsPlates_FinishAudience(void)
{
    LegendsPlates_CheckAudience();
    if (gSpecialVar_Result) FlagSet(FLAG_LA_MET_ARCEUS);
}

void LegendsPlates_ReadEngraving(void)
{
    u32 index = gSpecialVar_0x8004;
    u32 item = index < LEGENDS_PLATE_COUNT ? sPlateItems[index]
        : index == LEGENDS_PLATE_COUNT ? ITEM_BLANK_PLATE : ITEM_LEGEND_PLATE;
    StringCopy(gStringVar4, LegendsPlates_GetEngraving(item));
}
void LegendsPlates_SenseNext(void)
{
    const u8 *clue = LegendsPlates_GetSensingClue();
    if (clue != gStringVar4) StringCopy(gStringVar4, clue);
}
void ItemUseOutOfBattle_LegendsPlate(u8 taskId)
{
    StringCopy(gStringVar4, LegendsPlates_GetEngraving(gSpecialVar_ItemId));
    StringAppend(gStringVar4, COMPOUND_STRING("\p"));
    // Keep the count on the research Plate; individual Plates retain their
    // held-item descriptions and battle effects while becoming readable.
    if (gSpecialVar_ItemId == ITEM_BLANK_PLATE || gSpecialVar_ItemId == ITEM_LEGEND_PLATE)
    {
        ConvertIntToDecimalStringN(gStringVar1, LegendsPlates_CountCompleted(), STR_CONV_MODE_LEFT_ALIGN, 2);
        StringExpandPlaceholders(gStringVar2, COMPOUND_STRING("Resonances awakened: {STR_VAR_1}/17.\p"));
        StringAppend(gStringVar4, gStringVar2);
    }
    // The clue builder uses gStringVar4 for a location substitution. Preserve
    // the engraving before asking it for the current lead.
    u8 text[512];
    StringCopy(text, gStringVar4);
    const u8 *clue = LegendsPlates_GetSensingClue();
    StringAppend(text, clue);
    StringCopy(gStringVar4, text);
    DisplayItemMessage(taskId, FONT_NORMAL, gStringVar4, CloseItemMessage);
}

// Script entry points for the guardian/SOS chapter. They remain dormant until
// actual quest-trigger and battle-return scripts call them.
void LegendsPlates_ActivateQuest(void) {gSpecialVar_Result = LegendsPlates_Activate(gSpecialVar_0x8004);}
void LegendsPlates_RecordGuardianResult(void) {gSpecialVar_Result = LegendsPlates_GuardianWon(gSpecialVar_0x8004);}
void LegendsPlates_CollectResonance(void) {gSpecialVar_Result = LegendsPlates_ClaimGuardian(gSpecialVar_0x8004);}
