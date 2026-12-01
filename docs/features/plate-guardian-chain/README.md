# Plate guardians and Arceus audience

The Plate chapter has seventeen authored guardian encounters, followed by Birch awakening the Blank Plate and a one-time Arceus audience at Sinnoh Spear Pillar. Existing Plate indices, item IDs and receipt flags are unchanged. The manifest is data/legends_plate_guardians.json; src/data/legends_plate_sites.h contains its runtime location/level/lead data. Regenerate/check it with tools/la_world/story/plate_guardian_sites.py (--write to regenerate). The audit also verifies every approach connects to a map entrance in the static collision graph; field-move and story prerequisites remain separate.

## Journey

| Order | Plate / guardian | Location | Level |
|---|---|---|---|
| 1 | Meadow / Breloom | Petalburg Woods, Hoenn. near the western clearing | 30 |
| 2 | Fist / Hariyama | Granite Cave, Hoenn. in the northeastern B2F chamber | 32 |
| 3 | Flame / Ninetales | Fiery Path, Hoenn. in the warm central passage | 34 |
| 4 | Zap / Ampharos | New Mauville, Hoenn. in the southern machine hall | 36 |
| 5 | Toxic / Crobat | Meteor Falls, Hoenn. in the southwestern cavern | 38 |
| 6 | Earth / Claydol | Route 111, Hoenn. among the central desert sands | 40 |
| 7 | Splash / Milotic | Route 119, Hoenn. on the southern riverbank | 42 |
| 8 | Sky / Altaria | Route 114, Hoenn. in the southern rocky foothills | 44 |
| 9 | Stone / Aggron | Granite Cave, Hoenn. in the eastern 1F chamber | 46 |
| 10 | Spooky / Dusknoir | Mt. Pyre, Hoenn. beside the eastern 3F graves | 50 |
| 11 | Dread / Absol | Route 120, Hoenn. on the eastern rain-soaked ridge | 52 |
| 12 | Icicle / Froslass | Shoal Cave, Hoenn. deep in the low-tide ice room | 56 |
| 13 | Pixie / Clefable | Meteor Falls, Hoenn. in the rear moonlit chamber | 60 |
| 14 | Insect / Leavanny | Eterna Forest, Sinnoh. by the southern woodland trail | 64 |
| 15 | Iron / Magnezone | Fuego Ironworks, Sinnoh. inside the northern machine hall | 66 |
| 16 | Mind / Xatu | Lake Valor, Sinnoh. on the southern shore | 68 |
| 17 | Draco / Flygon | Spear Pillar, Sinnoh. on the central stone platform | 70 |

Each delivery awakens the next lead and speaks its precise location. The same clue remains readable from every Plate in the Bag. Guardians are visible only with an active or pending reward receipt; inventory ownership does not count. A full Bag leaves the victory pending and allows collection without another battle. Loss, escape and decline remain retryable. The existing SOS battle framework supplies the same aura boosts, reinforcement limits and capture prohibition as Meadow.

The four Sinnoh guardians are postgame: they stay hidden until Hoenn League victory, and this chapter does not clear existing natural-rift seals or replace their research prerequisites. The lead explicitly explains that League requirement before travel. Kanto and Johto maps lacking connected travel access were not used as unreachable quest destinations.

## Save compatibility

Older saves with Meadow already collected awaken the next lead on a guardian map load, a Plate read or Birch conversation. Existing rewards are not duplicated or removed. Unstarted research still needs Birch's initial Meadow lead. FLAG_TEMP_13 is reserved for the guardian on each listed map. No map geometry, warps, existing actors or pickups are replaced.

FLAG_LA_MET_ARCEUS reserves unused flag 0x91B separately from FLAG_LA_LEGEND_PLATE_AWAKENED. Existing awakened saves can still receive the new audience. The Silent Plate quest remains active after Birch's upgrade until the audience completes; its metadata changes to the Spear Pillar destination.

## Arceus

After the Legend Plate awakening, the protagonist senses a final call at Spear Pillar. Approaching the dais triggers a white flash and a normal Arceus overworld apparition. Its words are explicitly telepathic, using a distinct ARCEUS speaker and readable gold-brown text. The protagonist responds and asks about their connection. Arceus reveals only that a spark of itself abides within them, affirms their freedom to choose, says “We shall meet again,” and vanishes. No battle, capture or gift is added.

Spear Pillar reserves FLAG_TEMP_14 for the apparition and VAR_TEMP_1 for the approach trigger. Only the final return of the scene marks the persistent audience receipt. Leaving and returning does not replay a completed scene.

## Validation

The native test tools/la_world/storage/test_plate_guardian_chain.py exercises all seventeen map actors and actual field-to-battle-to-reward returns, a full-Bag retry, decline, insufficient party, escape, postgame visibility, next-lead sequencing, return visits, Birch's upgrade, the real audience coordinate trigger, actor appearance/disappearance, restored controls and native save/reload. The deterministic field-return fixture replaces the test opponent's moves with Splash and clears its ability after checking the real introduction, then uses a direct fixed-damage attack to finish; production teams are unchanged. The separate native SOS regression exercises ally arrivals and loss. It runs generated disposable saves and never loads a user's battery save. Validation output and screenshots are stored beside this document.
