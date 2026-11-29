#ifndef GUARD_LEGENDS_NEWS_H
#define GUARD_LEGENDS_NEWS_H
struct WildPokemonInfo;
struct LegendsOutbreak {u16 map, species; u8 minLevel, maxLevel;};
bool32 LegendsNews_GetOutbreak(u32 region, struct LegendsOutbreak *out);
bool32 LegendsNews_TryOutbreak(const struct WildPokemonInfo *info, u32 area, u8 *index);
u32 LegendsNews_WeatherOverride(u32 map, u32 normal);
bool32 LegendsNews_GetAnomaly(u32 region, u16 *map, u8 *weather);
void LegendsNews_WeatherReport(void);
void LegendsNews_OutbreakReport(void);
#endif
