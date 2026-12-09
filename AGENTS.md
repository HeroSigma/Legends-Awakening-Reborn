# Project working instructions

## Release ROM policy

User instruction: use ONE permanent playable release file:
C:/Users/aadair/Downloads/Legends-Awakening-Reborn/Legends-Awakening-Reborn.gba
(WSL: /mnt/c/Users/aadair/Downloads/Legends-Awakening-Reborn/Legends-Awakening-Reborn.gba).

After a requested rebuild, replace this ROM in place. Do not create a new version-named ROM or release folder for routine updates. Preserve its paired Legends-Awakening-Reborn.sav; never overwrite, delete or reset it during packaging. The initial migration may copy the previous RTC-Friendly-Intro battery save only if the permanent save does not exist. Existing archival ROMs remain untouched.

## Protagonist dialogue

Aren and Aria are speaking protagonists. In story conversations, give the player spoken questions, responses and decisions using SP_NAME_PLAYER and their chosen name. Internal thoughts are occasional characterization, not a substitute for participation. NPCs should respond to what the player actually says instead of inferring an unspoken request. Preserve existing story flags, rewards and scene gates when improving dialogue unless a progression change is explicitly needed.

Use the established dialogue colors: player LIGHT_BLUE, Brendan GREEN, May/Red RED, Wally LIGHT_GREEN. The field message renderer supplies these defaults from the active speaker; explicit script color controls remain supported. Unnamed researcher/narrator dialogue uses the normal readable color; named professors use their character colors.

Evil-team field dialogue uses the central affiliation palette in src/field_name_box.c. Giovanni/Rocket crimson, Aqua deep blue, Magma burnt orange, Cyrus/Galactic violet, Triad/Plasma steel blue, Flare scarlet, Skull charcoal, Yell magenta, Star dark gold, Aether teal. Use the corresponding SP_NAME_TEAM_* speaker tags for future faction dialogue; restore SP_NAME_NONE after conversations. See docs/story/spoken_protagonist/faction-colors.md.

Named rivals and professors use the central custom speaker palette; see docs/story/spoken_protagonist/character-colors.md. Birch uses forest green. Preserve established player/Brendan/May/Red/Wally colors. Use SP_NAME_<NAME> tags for newly authored character dialogue.

## Story polish workflow

Polish the completed story rather than bulk-editing untouched or future scenes. When adding a new scene, review its dialogue, line fit, speaker colors, staging and progression as part of that scene's work. Keep Aren/Aria speaking naturally and retain established character voices.

## Villain alliance canon

Giovanni has united the villain factions. Their operations support a coordinated
plan; distinct ambitions and disagreements do not make them independent enemies.
The completed Hoenn scenes must reflect shared research, equipment and orders.
Do not write Aqua, Magma, Galactic or the Shadow Triad as unrelated competing
investigations unless an explicitly authored deception explains it.

The first Woods scene uses anonymous, faction-colored speaker aliases.
Giovanni's name is first explicitly heard during the Kanto Power Plant shutdown
interruption (FLAG_LA_HEARD_GIOVANNI). The subsequent Paradigm call connects that
name to Norman's description, without revealing every allied leader.
Only use the player's acquired knowledge in later dialogue. Existing saves that
already finished the rescue must not replay it or claim to remember the new radio.


## Saved raid research decision (2026-11-07)

User requested retaining the raid review for future implementation. Prefer a native
pokeemerald-expansion implementation: PR #10319 for newer battle hooks and compact
state, PR #2869 for intro/partner UI, 2v1 presentation and capture-flow references.
CFRU is a behavioral reference, not a FireRed engine transplant. Both Expansion
PRs were closed/unmerged WIP at review; do not treat their feature lists as tested
working code. First prove one isolated Max Raid before adding world dens.
Read docs/features/raids/expansion-pr-review.md and cfru-feasibility.md before work.
Measure runtime battle heap separately from static EWRAM headroom. Preserve story
capture restrictions, ordinary gimmick selection, storage and quest/rift gates.
This is saved research, not authorization to start implementing raids now.

## Test ROM policy

User instruction (2026-11-08): keep ONE reusable test ROM beside the permanent main ROM:
C:/Users/aadair/Downloads/Legends-Awakening-Reborn/Legend Test.gba
(WSL: /mnt/c/Users/aadair/Downloads/Legends-Awakening-Reborn/Legend Test.gba).
For future test builds, replace this test ROM in place; do not create version-named test ROMs or new release folders. Keep the main release ROM unchanged for test-only work. Preserve Legend Test.sav and the main release save; never overwrite, delete or reset either during packaging.


## Branch workflow (user instruction, 2026-11-08)

main is the complete integrated project and must be the GitHub default branch.
Create a new feature/*, fix/* or art/* branch from current main before making any
non-story change. Story work may use main or a story/* branch. Keep main inclusive
of completed work by merging finished branches after appropriate validation.
Do not develop non-story features directly on main. Preserve existing branches.
The current regional atlas work is tracked on feature/world-map-hub.

## Silph chapter reserved state

Reserve 0x26D–0x280 for the twenty independent past-Silph door flags, and 0x2AD–0x2B8 for Blue/Flannery/key/Porygon/loot state. Native FireRed door flags overlap Hoenn events and must not be used. See docs/story/silph-security/README.md for key and reward placement.

## Past Saffron occupation

The FireRed-based past Silph cast uses independent defeat flags 0x281–0x28F and 0x298–0x29E in addition to the original 0x290–0x297. These are reserved, despite their legacy UNUSED aliases. Keep profile slot 11 for Cozmo's Magma grunt; restored Silph opponents use slots 12–33. Preserve Wally, the ninth-floor elevator Card Key and the custom two-Giovanni finale; never import vanilla FR story flags or clear the tower on an ordinary grunt victory.

Only the nineteen ordinary past-Silph Rocket grunts use automatic sight and approach. Scientists, Dalton and civilians stay interaction-only; Petrel and Ariana keep their scripted interactions. Preserve each grunt's private saved defeat flag and native single-battle flow.

## Major-character partners and Mt Chimney state

All named major-character overworld aces are shiny to match their battle aces.
Only Wally, Brendan and May progress through evolution stages; other characters
show their assigned ace form. Red and Pikachu always travel together. Wally uses
Ralts/Kirlia/Gallade before the Hoenn League, then Flygon. Keep player battles
legal for their cap, even when an NPC displays a fully evolved partner.
The roster in data/legends_character_aces.json records future appearances as well
as existing characters; version labels are planning references, not display names.
Reserve flags 0x2B9–0x2BB for the Chimney Magma/Aqua/Rocket guards and variable
0x40E3 (VAR_LA_CHIMNEY_GAUNTLET) for saved progress through their three battles.

## Player wardrobes

Style changes actual garments, not color presets. Keep separate male/female
wardrobes: Aren has male-inspired outfits; Aria has female-inspired outfits.
Preserve their own head, hair and face art. The first classic garment (0xC201 in
VAR_LA_PLAYER_OUTFIT) is Red's vest for Aren and Leaf's top/skirt for Aria.
Clothes and Accent remain independent color controls. Do not label palette-only
variants as new outfit styles or swap full donor-character identities into players.

The Johto-inspired wardrobe slot (0xC202) is Gold jacket for Aren and Lyra overalls for Aria. Keep real garment choices gender-specific and preserve original player heads/faces; never replace this with a palette-only style.

The Silver/Kris wardrobe slot (0xC203) is Silver jacket for Aren and Kris cropped jacket/cycling shorts for Aria. Keep earlier garments available and colors independent.

## Release inputs across worktrees

Before packaging from a secondary worktree, inspect the user's canonical checkout
for saved map edits. When those edits are authorized for the release, copy them
into the build inputs before rebuilding and verify the resulting map data. Merely
preserving edits in another checkout does not include them in the playable ROM.
Keep unrelated research files intact and verify user map bytes when integrating.

## Devon letter reward state

Reserve FLAG_UNUSED_0x905 as FLAG_LA_STONE_SHINY_CHARM. Mr. Stone's
letter-delivery reward is independent of FLAG_RECEIVED_EXP_SHARE, since the
player now starts with EXP Share. Older saves that delivered the letter may
claim the Shiny Charm once. Preserve this separation when editing the scene.

## Cap training transaction state

Reserve FLAG_UNUSED_0x906 as FLAG_LA_TRAINING_CAP_KIT for the optional
post-Brawly starter kit. Stat-editor previews must remain drafts until an
explicit Apply; charge at most one Gold Cap for IVs and one regular Cap for EVs
per confirmed Pokémon batch. Do not reintroduce live writes on slider input.

## Gimmick shop milestones

Ordinary Z-Crystals unlock in Legends Store after Brawly (tier 2), and ordinary
Mega Stones after Wattson (tier 3). Legendary/Mythical-specific stones/crystals
are excluded from Store display and purchases; preserve already owned copies.
Wattson's pre-Dynamo story battle always selects Mega Manectric, including
retries after losses. Once the Dynamo Badge is earned, retain rotating rematches.

## Quest relic acquisition policy

`Item_IsQuestRelic` in src/item_acquisition.c reserves Legendary-specific relics,
Plates, Memories and Drives from ordinary shop catalogs and payment paths.
Legends Store and normal Poke Marts must share this rule. Do not clear owned
copies or block scripted awards/use. A future Devon Memory vendor requires an
explicit dedicated acquisition path after Type: Null; do not weaken the ordinary
shop rule or treat possession as a story/quest unlock. Decorative shops are
outside this item policy. Generic battle Orbs, Mints, fossils and treasures remain
ordinary stock; do not classify items by fragments of their names.

## Galar recovery and Unova retirement

The reviewed Galar subset has 56 map records in bank 119, with 92 validated door
entries and 36 connections. It is a map/travel foundation; donor scripts, NPCs,
wild tables and a public story portal are not imported. Do not claim the full
Galar campaign is present. Remaining donor candidates require review and space.
Keep the Unova tombstone map/layout slots stable; original wrappers/layout rows
are archived under archives/unova-retired-20261128, and source map binaries are
retained. The retired-bank redirect must keep naming the replacement constants.
Galar metatiles use three layers and compact IDs. Do not rerun older two-layer
import/repair tools on them. See docs/la_world/galar_recovery/README.md and the
packing receipt; full pre-packed definitions are archived for future editing.

## Plate quest foundation

Work only in the canonical Legends-Awakening-Reborn directory; the retired Saffron worktree is removed. Blank/Legend Plate IDs 877/878 remain alongside ordinary Plates, not Mega Stones. Reserve flags 0x8E5?0x8F5 and 0x907?0x919 for Plate research/guardian receipts. Quest IDs 46?63 use this dedicated state; never extend the old quest ledger into Gym flags. Physical Plate ownership is not guardian completion. Preserve retryable reward delivery and Birch-only final awakening. The Meadow guardian now has a Birch lead and SOS encounter in Petalburg Woods. All seventeen guardians now have authored sites and sequential leads in data/legends_plate_guardians.json. Sinnoh sites retain the League gate and existing rift seals. Adaptive Judgment remains subsequent work.

## Plate guardian SOS

The first playable guardian is Meadow/Breloom in Petalburg Woods at (17,19), local ID 17. TEMP_13 is reserved for its map-load visibility. Birch activates its lead after Blank Plate research, including an older-save catch-up. The full authored chain unlocks only the next guardian after successful delivery; retain the explicit Birch lead for Meadow. Use the dedicated SOS battle return to record victory; normal wild/trainer battles must not create receipts. SOS uses native doubles, two battle-ready player Pok?mon, at most two sequential reinforcements, and no capture in guardian battles. Preserve retry and pending reward behavior. See docs/features/plate-guardian-sos/README.md.

## Random wild SOS

Ordinary wild encounters and the dedicated DexNav battle script can enable SOS at a 1-in-8 rate with two ready player Pok?mon. Preserve the current player-controlled doubles format and same-species/form helpers. Calls are 25/50/75 percent by remaining HP, with one helper at a time and two arrivals maximum. Ordinary SOS remains catchable with one foe left and must never award Plate receipts. Keep trainer/story/Legendary/Mythical encounters excluded; the dedicated DexNav entry must not broaden random SOS to generic scripted battles. See docs/features/random-wild-sos/README.md.

## Regional weather forecasts

Use the reviewed climate policy in src/data/legends_weather.h and docs/features/regional-weather/areas.json. Never assign arbitrary weather to every outdoor or donor map. Forecasts share a regional half-hour clock front and must preserve indoor, special-area and script-controlled conditions. Explicit SetWeather/SetSavedWeather relinquishes forecast ownership; locked scenes/fades defer live updates. Keep desert coordinate-weather zones intact. Do not add save fields, seasons or movement penalties implicitly.

## TV weather and outbreaks

The standard TV script offers regional weather/outbreak bulletins after the Pokedex, preserving normal programs and Lati emergency priority. Tracker-gated rift advisories intentionally allow unusual snow/mist on one reviewed ordinary map per region per hour; TV and field weather must use the same selection. Scripted weather always wins. Outbreaks rotate every six hours and prefer one species from a map's effective local land table at 60 percent. Do not inject foreign species, raise object counts, replace DexNav targets, or retain pointers to remote progression-cache views across wild generation. No persistent save state is added. See docs/features/tv-weather-outbreaks/README.md.

## Two independent playthrough profiles

The user chose external two-file profiles to retain 60-box support and native recovery banks. The installed entry point is Legends Awakening - Save Slots.cmd beside the permanent ROM. Source is tools/save_profiles. Preserve SaveProfiles/Data, active-profile.json and the paired active .sav during releases. Never switch profiles while mGBA is open or silently replace an archive after ambiguous recovery. Keep profile-specific savestate paths and autoload=0 in launch arguments; the user normally has global autoload enabled. Installation must not initialize/swap the active save while a game is running. Difficulty stays inside each profile's native game save. See docs/features/save-profiles/README.md.

## Hidden grotto state and Z-Power progression

All 75 Hoenn Secret Base entrances are now grottos, reusing 24 interiors. Reserve
VAR_UNUSED_0x408B and route-state vars 0x4064-0x4068, 0x406A-0x406E, 0x4070
for the entrance identity and packed victory/claim/daily receipts. Do not reuse
these for route scenes. Site order in data/legends_grottos.json is save-stable.
Secret Power receipt unlocks grotto access and ordinary Z-Crystal shop stock;
the first crystal Totem victory unlocks the Z-Power Ring. This supersedes the
Brawly Z-shop milestone and Rowan's former ring gift. Preserve existing items.
Do not restore crystal Gym/loose-pickup awards or bypass Totem receipts with
inventory ownership. Only daily supply bits reset; victory/claim bits persist.
See docs/features/hidden-grottos/README.md and keep Plate SOS receipts separate.

## Grotto floor repair, Rowan partner and Gym Gems

The 24 grotto layouts now contain permanent normal floors where PCs, scenery
and holes used to block movement. Do not restore decoration holes or patch a
guessed PC coordinate at runtime. Preserve connected interiors and reachable
item placements; validate movement behavior as well as collision bits.
All enemy Totem forms and active guardian SOS sessions are uncatchable, even
with Master/Strange Balls. Preserve ordinary wild/SOS capture rules.
Rowan offers one level-5 Sinnoh starter with confirmation and native PC delivery.
Reserve FLAG_UNUSED_0x91A as FLAG_LA_ROWAN_STARTER; full storage cannot consume
the receipt. Route 110 Rowan uses FLAG_TEMP_2, independent of Birch's TEMP_1,
and appears for completed-scene saves until the gift is taken.
All eight native Hoenn Gym TM gifts are now five matching Gems, retaining the
existing one-time receipt flags. Trial quest rewards remain independent.

## Plate guardian chain and Arceus audience

User says Porymap is always closed; do not routinely ask them to close it again without evidence it is running. The guardian manifest is data/legends_plate_guardians.json, with existing receipt indices unchanged. FLAG_TEMP_13 controls the one guardian per site; Spear Pillar also reserves TEMP_14 for the apparition and VAR_TEMP_1 for its audience trigger. FLAG_UNUSED_0x91B is FLAG_LA_MET_ARCEUS, separate from Birch's Legend Plate awakening. Postgame Sinnoh guardians retain the League and existing rift seals. No Arceus capture or gift is part of this brief telepathic meeting.

## Rival ace level advantage (2026-12-07)

Named rival aces use min(100, current player level cap + 1). This applies only to slot 5 of Brendan/May route teams, Wally teams, Red, Leaf/Green, Silver's Rustboro team and Barry's Route 110 team. Other slots and non-rival trainers retain existing scaling. Use LegendsTrainer_MemberLegalForTrainer for contextual trainer audits; generic MemberLegal remains strict. Build legal species and moves at the ace's actual level. Player EXP caps and Wally's post-League Flygon progression remain unchanged. May's Chimney field evolution uses the same ace level.

## Hoopa introduction and mountain reunion

FLAG_UNUSED_0x91C is FLAG_LA_KNOWS_HOOPA; FLAG_UNUSED_0x91D is FLAG_LA_UNDERSTANDS_POKEMON. The Pokedex names Hoopa before departure. New Silph escapes return to Mt Chimney (10,8), with VAR_LA_ASHES_STATE 5 pending the mountain reunion and 6 after the Paradigm report. Mt Chimney TEMP_8 hides the temporary returning Wally/Kirlia; TEMP_7 controls the portal. Hoopa's first telepathic invitation establishes Pokemon understanding before its companion/gift flags are granted. Preserve the level-50 joining requirement and native PC/full-storage handling. Flannery's existing town-to-Gym scene remains available when the player subsequently reaches Lavaridge.
