# Regional weather forecasts

A curated policy covers 266 named outdoor maps across Hoenn, Kanto, Johto, the restored Galar subset and existing Sinnoh areas. See areas.json for every assignment. Unreviewed donor placeholders, retired maps, interiors, caves, underwater areas and special maps are not automatically included. No map geometry, object events or map files were edited.

Each region has a stable half-hour weather front based on its saved daily seed and the existing local clock. Nearby areas interpret the same front through their climate profile. Entering a building, re-entering a route or consuming battle RNG does not reroll it.

| Climate | Clear / clouds | Rain / storm | Other |
| --- | --- | --- | --- |
| Inland | 65% / 20% | 13% / 2% | None |
| Coast | 60% / 20% | 17% / 3% | None |
| Forest | 65% shade | 15% rain | 20% mist |
| Cold | 30% clear, 20% overcast | None | 50% snow |
| Ash country | 20% clear | None | 80% volcanic ash |

Existing desert coordinate-weather zones, Lavaridge, Route 119/120/123 weather, authored rain, abnormal weather and other unlisted special conditions stay under the native map/script system. Ordinary climate rolls never add snow or sandstorms to tropical towns/routes. The later TV advisory feature adds explicitly identified, tracker-gated rift anomalies on a small rotating selection; see ../tv-weather-outbreaks/README.md.

Forecasts can transition while standing outdoors. The weather task checks roughly every four seconds and waits during scripts, locked scenes, fades and unfinished weather transitions. Explicit SetWeather/SetSavedWeather calls relinquish forecast control until a new map forecast is initialized. This protects authored weather even when it matches the current forecast.

Existing saves need no conversion. Saved weather remains usable; entering a covered outdoor map initializes forecast control. The module adds no persistent save fields or flags, and does not replace the clock or add seasons, movement penalties or new storm graphics. Native weather effects, palette handling, rain statistics and battle inheritance are reused.

## Validation

Native mGBA tests verify every climate's possible conditions, deterministic forecasts, neighboring map agreement, building transitions, scripted overrides, idle refresh, scene locks, desert protection, actual fog/snow rendering and rain inheritance in battle. Screenshots and validation.json record the tested ROM. Emulator saves are isolated from the user's save.

## Reference

The requested discussion at https://www.pokecommunity.com/threads/weather-seasons-etc.501482/ describes unfinished example code. This implementation extends the project's existing native weather infrastructure rather than importing its standalone console loop.
