#include "global.h"
#include "legends_weather.h"
#include "field_weather.h"
#include "rtc.h"
#include "legends_news.h"
#include "script.h"
#include "constants/maps.h"
#include "constants/map_types.h"
enum Climate {CLIMATE_INLAND, CLIMATE_COAST, CLIMATE_FOREST, CLIMATE_COLD, CLIMATE_ASH};
#include "data/legends_weather.h"
static EWRAM_DATA struct {
    u32 slot;
    u16 map;
    u8 region, climate, lastWeather, owned, timer;
} sClimate = {0};

u32 LegendsWeather_Forecast(u32 region, u32 climate, u32 slot, u32 seed)
{
    // A regional weather front uses a private hash: entering a house or rolling
    // a battle RNG does not reroll it. Profiles interpret the same front locally.
    u32 hash = seed ^ (region * 0x9E3779B9u) ^ (slot * 0x85EBCA6Bu);
    hash ^= hash >> 16;
    hash *= 0x7FEB352Du;
    hash ^= hash >> 15;
    u32 roll = hash % 100;
    switch (climate)
    {
    case CLIMATE_COAST:
        return roll < 60 ? WEATHER_SUNNY : roll < 80 ? WEATHER_SUNNY_CLOUDS
            : roll < 97 ? WEATHER_RAIN : WEATHER_RAIN_THUNDERSTORM;
    case CLIMATE_FOREST:
        return roll < 65 ? WEATHER_SHADE : roll < 85 ? WEATHER_FOG_HORIZONTAL : WEATHER_RAIN;
    case CLIMATE_COLD:
        return roll < 30 ? WEATHER_SUNNY : roll < 50 ? WEATHER_SHADE : WEATHER_SNOW;
    case CLIMATE_ASH:
        return roll < 20 ? WEATHER_SUNNY : WEATHER_VOLCANIC_ASH;
    default:
        return roll < 65 ? WEATHER_SUNNY : roll < 85 ? WEATHER_SUNNY_CLOUDS
            : roll < 98 ? WEATHER_RAIN : WEATHER_RAIN_THUNDERSTORM;
    }
}
u32 LegendsWeather_GetSlot(void)
{
    RtcCalcLocalTime();
    return (u32)(u16)gLocalTime.days * 48 + gLocalTime.hours * 2 + gLocalTime.minutes / 30;
}
const struct ClimateArea *LegendsWeather_GetAreas(u32 *count)
{
    *count = ARRAY_COUNT(sClimateAreas);
    return sClimateAreas;
}
void LegendsWeather_Cancel(void) {sClimate.owned = FALSE;}
u32 LegendsWeather_ResolveMap(u32 baseWeather)
{
    sClimate.owned = FALSE;
    u32 map = (gSaveBlock1Ptr->location.mapGroup << 8) | gSaveBlock1Ptr->location.mapNum;
    if (gMapHeader.mapType != MAP_TYPE_TOWN && gMapHeader.mapType != MAP_TYPE_CITY
        && gMapHeader.mapType != MAP_TYPE_ROUTE && gMapHeader.mapType != MAP_TYPE_OCEAN_ROUTE)
        return baseWeather;
    // Runtime header changes take precedence over the reviewed static policy.
    if (baseWeather != WEATHER_NONE && baseWeather != WEATHER_SUNNY
        && baseWeather != WEATHER_SUNNY_CLOUDS && baseWeather != WEATHER_SHADE
        && baseWeather != WEATHER_SNOW) return baseWeather;
    for (u32 i = 0; i < ARRAY_COUNT(sClimateAreas); i++)
    {
        if (sClimateAreas[i].map != map) continue;
        if (sClimateAreas[i].baseWeather != baseWeather) return baseWeather;
        sClimate.map = map;
        sClimate.region = sClimateAreas[i].region;
        sClimate.climate = sClimateAreas[i].climate;
        sClimate.slot = LegendsWeather_GetSlot();
        sClimate.lastWeather = LegendsWeather_Forecast(sClimate.region, sClimate.climate,
            sClimate.slot, gSaveBlock1Ptr->dailySeed);
        sClimate.lastWeather = LegendsNews_WeatherOverride(map, sClimate.lastWeather);
        sClimate.owned = TRUE;
        return sClimate.lastWeather;
    }
    return baseWeather;
}
void LegendsWeather_Tick(void)
{
    if (!sClimate.owned || ++sClimate.timer != 0) return;
    if (ArePlayerFieldControlsLocked() || ScriptContext_IsEnabled()
        || gWeatherPtr->palProcessingState != WEATHER_PAL_STATE_IDLE
        || gWeatherPtr->currWeather != gWeatherPtr->nextWeather) return;
    u32 map = (gSaveBlock1Ptr->location.mapGroup << 8) | gSaveBlock1Ptr->location.mapNum;
    if (map != sClimate.map || GetSavedWeather() != sClimate.lastWeather)
    {
        sClimate.owned = FALSE;
        return;
    }
    u32 slot = LegendsWeather_GetSlot();
    if (slot == sClimate.slot) return;
    sClimate.slot = slot;
    u32 weather = LegendsWeather_Forecast(sClimate.region, sClimate.climate,
        slot, gSaveBlock1Ptr->dailySeed);
    weather = LegendsNews_WeatherOverride(map, weather);
    if (weather == sClimate.lastWeather) return;
    // Use the normal native transition and rain counter, then restore ownership
    // which explicit SetWeather calls intentionally cancel.
    SetWeather(weather);
    sClimate.lastWeather = weather;
    sClimate.owned = TRUE;
}
