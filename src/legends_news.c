#include "global.h"
#include "legends_news.h"
#include "legends_weather.h"
#include "wild_encounter.h"
#include "dynamic_encounters.h"
#include "wild_progression.h"
#include "regional_map_names.h"
#include "region_map.h"
#include "constants/map_types.h"
#include "overworld.h"
#include "pokemon.h"
#include "event_data.h"
#include "dexnav.h"
#include "rift_tracker.h"
#include "random.h"
#include "rtc.h"
#include "string_util.h"
#include "constants/maps.h"
#include "constants/weather.h"
#include "constants/flags.h"
#include "constants/wild_encounter.h"
extern const u32 gWildMonHeaderCount;

static u32 Mix(u32 x)
{
    x ^= x >> 16; x *= 0x7FEB352D; x ^= x >> 15;
    return x;
}
static u32 HeaderMap(u32 h)
{
    return (gWildMonHeaders[h].mapGroup << 8) | gWildMonHeaders[h].mapNum;
}
static bool32 AllowedSpecies(u32 species)
{
    if (species == SPECIES_NONE || species >= NUM_SPECIES || !IsSpeciesEnabled(species)) return FALSE;
    const struct SpeciesInfo *s = &gSpeciesInfo[species];
    return !(s->isRestrictedLegendary || s->isSubLegendary || s->isMythical
        || s->isUltraBeast || s->isParadox || s->isTotem || s->isMegaEvolution
        || s->isPrimalReversion || s->isGigantamax);
}
static u32 RegionForMap(u32 map)
{
    u32 count;
    const struct ClimateArea *a = LegendsWeather_GetAreas(&count);
    for (u32 i = 0; i < count; i++)
        if (a[i].map == map) return a[i].region;
    return 0;
}
static u32 NewsRegion(void)
{
    u32 count;
    const struct ClimateArea *a = LegendsWeather_GetAreas(&count);
    for (u32 i = 0; i < count; i++)
    {
        const struct MapHeader *m = Overworld_GetMapHeaderByGroupAndId(MAP_GROUP(a[i].map), MAP_NUM(a[i].map));
        if (m->regionMapSectionId == gMapHeader.regionMapSectionId) return a[i].region;
    }
    return 1;
}
static const u8 *MapName(u32 map)
{
    const struct MapHeader *header = Overworld_GetMapHeaderByGroupAndId(MAP_GROUP(map), MAP_NUM(map));
    const u8 *name = RegionalMapDisplayName(header);
    return name ? name : GetMapName(gStringVar3, header->regionMapSectionId, 0);
}
static bool32 SelectLandSlot(const struct WildPokemonInfo *info, u32 hash, u8 *index)
{
    if (!info) return FALSE;
    for (u32 i = 0; i < NUM_LAND_MONS_ENCOUNTER_SLOTS; i++)
    {
        u32 n = (hash + i) % NUM_LAND_MONS_ENCOUNTER_SLOTS;
        if (AllowedSpecies(info->wildPokemon[n].species))
        {
            *index = n;
            return TRUE;
        }
    }
    return FALSE;
}
// Cache only the header, never a pointer into the four-entry progression view.
// Effective species/levels are resolved afresh, so badge/story changes still apply.
static EWRAM_DATA struct {u32 signature; u16 header; bool8 valid;} sOutbreak[5] = {0};
static u32 OutbreakHeader(u32 region)
{
    if (region < 1 || region > 5) return gWildMonHeaderCount;
    u32 slot = LegendsWeather_GetSlot() / 12; // six-hour windows
    u32 signature = Mix(gSaveBlock1Ptr->dailySeed ^ slot ^ (region << 24));
    if (sOutbreak[region - 1].valid && sOutbreak[region - 1].signature == signature)
        return sOutbreak[region - 1].header;
    u32 count;
    const struct ClimateArea *a = LegendsWeather_GetAreas(&count);
    u32 chosen = gWildMonHeaderCount;
    for (u32 j = 0; j < count; j++)
    {
        const struct ClimateArea *candidate = &a[(signature + j) % count];
        if (candidate->region != region) continue;
        for (u32 h = 0; h < gWildMonHeaderCount; h++)
        {
            if (HeaderMap(h) != candidate->map) continue;
            bool32 land = FALSE;
            for (u32 t = 0; t < TIMES_OF_DAY_COUNT; t++)
                if (gWildMonHeaders[h].encounterTypes[t].landMonsInfo) land = TRUE;
            if (land) chosen = h;
            break;
        }
        if (chosen != gWildMonHeaderCount) break;
    }
    sOutbreak[region - 1].signature = signature;
    sOutbreak[region - 1].header = chosen;
    sOutbreak[region - 1].valid = TRUE;
    return chosen;
}
static u32 OutbreakHash(u32 region)
{
    return Mix(gSaveBlock1Ptr->dailySeed ^ (LegendsWeather_GetSlot() / 12) ^ (region * 7919));
}
bool32 LegendsNews_GetOutbreak(u32 region, struct LegendsOutbreak *out)
{
    u32 h = OutbreakHeader(region);
    if (h >= gWildMonHeaderCount) return FALSE;
    u32 time = GetTimeOfDayForEncounters(h, WILD_AREA_LAND);
    const struct WildPokemonInfo *info = GetEffectiveWildEncounterTypes(h, time)->landMonsInfo;
    u8 slot;
    if (!SelectLandSlot(info, OutbreakHash(region), &slot)) return FALSE;
    out->map = HeaderMap(h);
    out->species = info->wildPokemon[slot].species;
    out->minLevel = info->wildPokemon[slot].minLevel;
    out->maxLevel = info->wildPokemon[slot].maxLevel;
    return TRUE;
}
bool32 LegendsNews_TryOutbreak(const struct WildPokemonInfo *info, u32 area, u8 *index)
{
    if (area != WILD_AREA_LAND || gDexNavSpecies != SPECIES_NONE || FlagGet(DN_FLAG_SEARCHING))
        return FALSE;
    u32 map = (gSaveBlock1Ptr->location.mapGroup << 8) | gSaveBlock1Ptr->location.mapNum;
    u32 region = RegionForMap(map), h = OutbreakHeader(region);
    if (h >= gWildMonHeaderCount || HeaderMap(h) != map) return FALSE;
    u8 slot;
    // This deliberately uses the caller's already-resolved table. Looking up a
    // remote progression view here could evict that table while it is in use.
    if (!SelectLandSlot(info, OutbreakHash(region), &slot) || Random() % 100 >= 60)
        return FALSE;
    *index = slot;
    return TRUE;
}
bool32 LegendsNews_GetAnomaly(u32 region, u16 *map, u8 *weather)
{
    if (!RiftTracker_IsActive() || region < 1 || region > 5) return FALSE;
    u32 count;
    const struct ClimateArea *a = LegendsWeather_GetAreas(&count);
    u32 hash = Mix(gSaveBlock1Ptr->dailySeed ^ (LegendsWeather_GetSlot() / 2) ^ (region * 104729));
    for (u32 j = 0; j < count; j++)
    {
        const struct ClimateArea *candidate = &a[(hash + j) % count];
        // Only ordinary reviewed towns/routes: never override a cold, forest,
        // ash, desert or authored special-weather map.
        if (candidate->region != region || candidate->climate > 1) continue;
        const struct MapHeader *header = Overworld_GetMapHeaderByGroupAndId(MAP_GROUP(candidate->map), MAP_NUM(candidate->map));
        if (header->weather != candidate->baseWeather
            || (header->mapType != MAP_TYPE_TOWN && header->mapType != MAP_TYPE_CITY
                && header->mapType != MAP_TYPE_ROUTE && header->mapType != MAP_TYPE_OCEAN_ROUTE)) continue;
        *map = candidate->map;
        *weather = (hash & 1) ? WEATHER_SNOW : WEATHER_FOG_HORIZONTAL;
        return TRUE;
    }
    return FALSE;
}
u32 LegendsNews_WeatherOverride(u32 map, u32 normal)
{
    u16 target; u8 weather;
    if (LegendsNews_GetAnomaly(RegionForMap(map), &target, &weather) && target == map)
        return weather;
    return normal;
}
void LegendsNews_WeatherReport(void)
{
    u16 map; u8 weather;
    if (LegendsNews_GetAnomaly(NewsRegion(), &map, &weather))
    {
        StringCopy(gStringVar1, MapName(map));
        StringCopy(gStringVar2, weather == WEATHER_SNOW ? COMPOUND_STRING("unseasonal snow")
            : COMPOUND_STRING("unusual dense mist"));
        StringExpandPlaceholders(gStringVar4, COMPOUND_STRING(
            "REGIONAL WEATHER DESK\pUnusual conditions were reported!\n{STR_VAR_1}\pCurrent conditions:\n{STR_VAR_2}.\pConditions are unusual for this area.\nRift activity may be involved.\pThe advisory lasts for this hour.\nTravel carefully!"));
    }
    else
        StringCopy(gStringVar4, COMPOUND_STRING(
            "REGIONAL WEATHER DESK\pNo rift-weather advisory is active.\nLocal forecasts follow the climate.\pCoasts may see showers and storms.\nForests may have rain or mist.\pSnow is expected in cold areas.\nCheck again for unusual conditions!"));
}
void LegendsNews_OutbreakReport(void)
{
    struct LegendsOutbreak outbreak;
    if (LegendsNews_GetOutbreak(NewsRegion(), &outbreak))
    {
        StringCopy(gStringVar1, GetSpeciesName(outbreak.species));
        StringCopy(gStringVar2, MapName(outbreak.map));
        StringExpandPlaceholders(gStringVar4, COMPOUND_STRING(
            "Pokémon WATCH\pA mass outbreak was confirmed!\n{STR_VAR_1} are gathering.\pLOCATION:\n{STR_VAR_2}\pThese Pokémon are appearing more\noften in the area's grass.\pReports rotate every six hours.\nTheir usual neighbors remain too!"));
    }
    else
        StringCopy(gStringVar4, COMPOUND_STRING(
            "Pokémon WATCH\pNo mass outbreak is confirmed in\nthis region right now.\pWe'll bring you another update\nas soon as sightings arrive!"));
}
