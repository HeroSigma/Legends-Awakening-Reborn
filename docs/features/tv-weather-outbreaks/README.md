# Regional TV bulletins and rotating mass outbreaks

Standard TVs offer a weather-and-outbreak bulletin after the player receives the Pokedex. Yes plays both reports; No retains the original TV program flow. The player's home movie remains available, and the Latias/Latios emergency program retains priority. The bulletin does not consume normal TV shows or set their watched flags.

## Weather advisory

After the Rift Tracker is active, one reviewed ordinary town/route per region can have unusual snow or dense mist for the current clock hour. The same deterministic selection supplies both the TV location/condition and the actual field-weather override. These are explicit rift anomalies layered over the normal climate forecast, not unrestricted random weather everywhere.

Cold areas, forests, ash country, desert zones, unknown donor maps and authored special-weather maps are excluded from anomaly selection. Explicit scripted weather still takes precedence. Anomalies rotate hourly and ordinary climate weather resumes when the advisory moves elsewhere. A map must reload or reach its next half-hour forecast refresh to adopt a newly enabled tracker advisory.

## Mass outbreaks

One reviewed map with a native land encounter table is selected per region for each six-hour local-clock window, where encounter data exists. The species comes from that map's effective regional/story/badge/time-of-day encounter view. Legendary, Mythical, Ultra Beast, Paradox, Totem and battle-only forms are excluded. A region without usable live encounter data reports no confirmed outbreak.

On the selected map, a successful ordinary land-generation attempt has a 60% forced preference for the chosen local slot. Normal selection supplies the rest, so other local species remain; the final species frequency also includes its ordinary encounter weight. Grass battles, Sweet Scent and ordinary land overworld generation share this selection hook. This does not raise the number of overworld objects.

DexNav searches bypass the outbreak preference. Water/fishing tables, scripted encounters and trainers are not replaced. Existing scripted/native mass outbreaks retain their separate behavior and priority. Repel, level progression, normal shiny rolls, shiny egg-move chances and random SOS continue through the native generator.

TV reports and gameplay use the same schedule. Entering buildings or watching the news again does not reroll it. Effective species/levels are resolved afresh; only the selected header is cached. The wild-generation hook does not query remote progression views, which could invalidate its caller's table pointer.

## State and validation

No save-layout changes or new persistent flags/variables are required. The five-header cache occupies 40 bytes of temporary EWRAM. Selection uses saved daily seed and the existing local clock.

Native emulator tests cover tracker gating, actual anomaly weather, story overrides, outbreak stability/levels, a 500-encounter frequency sample, local diversity, DexNav/water/indoor exclusions, real TV viewing and both home-TV choices. User battery saves are never loaded by these tests.

The final build passed 23 TV/outbreak/anomaly checks and 22 existing climate-weather checks. In the final native sample, the selected species appeared in 311 of 500 ordinary land encounters.
