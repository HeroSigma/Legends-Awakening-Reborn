#ifndef GUARD_LEGENDS_WEATHER_H
#define GUARD_LEGENDS_WEATHER_H
u32 LegendsWeather_ResolveMap(u32 baseWeather);
void LegendsWeather_Cancel(void);
void LegendsWeather_Tick(void);
u32 LegendsWeather_Forecast(u32 region, u32 climate, u32 slot, u32 seed);
#endif
