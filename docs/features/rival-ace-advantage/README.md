# Rival ace level advantage

After the existing Dex milestone enables curated teams, the signature Pokemon in slot 5 of named rival teams uses `min(100, GetCurrentLevelCap() + 1)`. This covers all 18 Brendan/May route profiles, six Wally profiles, Red, Leaf/Green, Silver at Rustboro, and Barry on Route 110 (28 profiles total). Their other five members keep existing route scaling. Gym leaders, villains and other trainers retain their existing level rules.

The existing legal-species selector and move builder receive the ace's actual level, so evolution thresholds and level-up moves are evaluated at cap +1. Signature species policy remains in effect, including Red's Pikachu and Wally's post-League Flygon. May's Chimney field partner uses the same ace level for its evolution stage. The cache already keys on the current cap and Wally's League-dependent species.

Legality checks allow the bonus only with the rival trainer ID and signature slot. Generic legality checks remain capped; player EXP and progression caps are unchanged. The maximum remains level 100. No save fields changed.

Validation: full ROM build passed. `tools/la_world/story/test_rival_ace_advantage.py` passed 3,442 native mGBA checks across all 28 rival profiles and ten cap/League stages: exact ace levels, evolution availability, all team members' move/ability legality, wrong-slot rejection, strict cap checks, actual generated battle-party levels, non-rival regressions, and player EXP caps. The existing signature-party audit passed another 2,260 checks across 31 profiles, including shiny aces and Wally's same-cap League transition. Both tests use disposable batteries. See `validation.json` for the tested ROM hash and stage results.
