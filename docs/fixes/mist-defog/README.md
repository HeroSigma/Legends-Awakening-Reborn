# Mist coverage and Defog

Horizontal and diagonal mist now draw over BG1 foreground tiles, including treetops, while BG0 dialogue stays clear. Fog sprites previously used priority 2, behind priority-1 treetops, causing rectangular uncovered areas. Horizontal mist now selects priority 1 only for surface fog; the shared underwater haze retains priority 2. Diagonal fog also uses priority 1.

Defog was already enabled and requires a party Pokemon that knows the move. Native field-script testing confirmed it clears both horizontal and diagonal mist, frees the fog sprites and graphics, and restores player control. Clearing forecast fog cancels forecast ownership for the current visit, so even an expired forecast does not immediately restore it. Normal regional weather resumes after a new map visit. No save layout or Defog behavior was changed.

## Validation

- Full ROM build passed.
- `tools/la_world/storage/test_mist_defog.py`: 25 native mGBA checks passed with a disposable save. Covers a natural forest forecast, sprite layering, actual canopy pixel changes, unobscured dialogue, learned-move eligibility, both Defog scripts and resource cleanup, forecast ownership, map re-entry, underwater depth and rain rejection.
- Existing regional weather integration: 22 checks passed; results retained internally in `.la_work/mist-weather-regression`.
- `legacy_layering.png` recreates old priority 2 in emulator memory; `covered_trees.png` shows the fixed rendering. `dialogue_clear.png` confirms the dialogue layer remains above the mist. `cleared_H.png` and `cleared_D.png` show the actual Defog result.
- User battery saves were not loaded by either integration test.
