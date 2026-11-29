# Dewford practice raid: Dynamax and barriers

This remains an isolated trial on feature/max-raid-foundation, packaged only as Legend Test.gba. Main ROM and both battery saves are preserved.

## Corrected behavior

The boss intro now assigns attacker, target and scripting battler to Drednaw before running native Dynamax. Previously the state belonged to Drednaw but animation/HP commands targeted the player. Drednaw now receives the native icon, tint, growth animation and HP recalculation. Native animation returns to its normal display size after growing; it is not permanently enlarged.

Drednaw has six times normal HP (native level-10 Dynamax doubles HP, plus a trial-only multiplier of three). Its Dynamax lasts the battle. This does not multiply attack or defense.

The player can select Dynamax with START in the move menu, without owning a Band for this practice battle. Other gimmicks are disabled here. Red cannot reserve the shared team activation while the player chooses. If the player confirms without selecting Dynamax, Red claims it for Pikachu. Both cannot use it. Normal player/partner Dynamax duration remains native.

## Barriers and shock waves

Drednaw raises three segments at two-thirds and one-third HP. Incoming damage stops at each unused threshold, so a large hit cannot skip both phases. Active shields reduce direct damage by 90%; a normal damaging action removes one segment, a Max Move removes two. Multi-hit moves remove segments only once per action. At one HP the shield still breaks on successful damaging hits.

Shielded status moves and secondary effects targeting the boss are blocked, including the final breaking hit. Self effects remain usable. A broken shield lowers Defense and Special Defense two stages and deals separate ten-percent maximum-HP chip damage, stopping at the next unused threshold. A raised barrier cleanses the boss's nonvolatile status and negative stat changes, resets allied stat stages, and suppresses breakable allied abilities for that turn (preserving unsuppressable abilities and Ability Shield).

The small background HUD uses no object sprites; barrier messages and segment pips identify the current state.

## Validation

Native mGBA tests exercise actual command/move input for player priority and Red fallback, exact six-times HP, player HP isolation, both barrier phases, natural victory, exact party restoration, natural defeat, unchanged money/partner state, and ordinary-battle isolation. Barrier helpers additionally cover threshold protection, status blocking, secondary effects, Max Move segment damage, and the one-HP edge case.

Tests: tools/la_world/storage/test_raid_dynamax.py (player / red), test_raid_barriers.py, test_raid_barrier_flow.py, test_raid_loss.py. Each runs disposable emulator state, not user saves.

## Remaining raid work

This is not the complete PR #2869 feature list. Partner/rank selection UI, extra boss actions, complete rank tuning, post-victory capture, loot, faint/turn limits and cheering remain future work. The practice battle intentionally gives no capture, EXP or loot. Do not enable the unfinished BATTLE_TYPE_RAID capture path merely to identify this trial.
