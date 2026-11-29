# Hoenn hidden grottos and Z-Power discovery

All 75 existing Hoenn Secret Base entrances now lead to hidden grottos using the same 24 native interiors and return warps. No maps, tilesets or entrance locations were added. The location popup now reads Hidden Grotto. Furniture, PCs, ownership prompts and record-mixed trainers are no longer presented inside; existing saved base records are retained. Entrance identity is saved separately, so entrances sharing a layout never share rewards.

The Secret Power TM giver is on Route 111, just beyond Route 112. Receiving the TM unlocks all grotto entrances and ordinary Z-Crystal stock in Legends Store. A Pokemon does not need to carry the move. The nearby western tree at (13,19) holds the introductory Normalium Z/Gumshoos encounter, with Yungoos reinforcements. The player can start with any accessible crystal grotto; the first victory awards the Z-Power Ring from beside its crystal.

The 35 unique Z-Crystals already defined by the project each have one Totem encounter. Exact entrances, species, helpers and League seals are in data/legends_grottos.json; table order is a persistent save contract and must not be changed. Legendary/Mythical-specific crystals remain League-gated and excluded from ordinary shops. Signature crystals are included; Mega Stones with a Z suffix are not Z-Crystals.

Totems require two healthy, non-egg party members, use the existing player-controlled doubles SOS system, gain +1 Defense and Special Defense, and can call at most two sequential allies. Boss level is the current badge cap minus five; helpers are another five levels lower. Totem captures are blocked. Fleeing or losing leaves the encounter available. Grotto victories never grant Plate research receipts. The original Meadow Plate guardian remains separate.

Crystal victory and reward collection are separate persistent receipts. The ring is delivered before the crystal; failed inventory delivery leaves the crystal pending without requiring another battle. An already-owned crystal satisfies that inventory award without duplicating it, but ownership alone does not defeat the Totem. Existing saves retain all previously obtained items.

After a crystal is claimed, that grotto changes to daily supplies. The other 40 entrances provide daily supplies immediately after Secret Power. Each entrance permits one successful pickup per RTC day; a crystal claim also consumes that day's pickup. Supplies are Hyper Potion, Full Heal, Revive, Max Repel, Ultra Ball, Heart Scale, PP Up, Rare Candy or Bottle Cap. The saved daily seed fixes each entrance's item for that day, so re-entering or reloading cannot reroll it. Full stacks do not consume the pickup. Revisit the grotto after the normal RTC daily update for its new item; victory and crystal receipts never reset.

## Story and economy integration

Rowan's Route 110 scene now discusses the readings without awarding the ring. Signals at Sea completes from the professor meeting's native state rather than ring possession. Gym trial Z-Crystal rewards become Hard Stone (Roxanne), Black Belt (Brawly), Charcoal (Flannery), Silk Scarf (Norman), Twisted Spoon (Tate/Liza), and Mystic Water (Juan). Wattson's Manectite and Winona's Altarianite are unchanged. Existing claimed quest receipts remain claimed.

Earlier loose crystal pickups retain their event IDs and collection flags but now provide Max Revives. Silph's three scripted crystal pickups become Bottle Cap, PP Max and Rare Candy. Ordinary Z-Crystal shop access now depends on Secret Power instead of Brawly; Mega Stone and other shop milestones are unchanged.

## Save contract and validation

No SaveBlock or Flash layout changes. VAR_LA_GROTTO_CURRENT uses previously unused 0x408B. Victory bits use 0x4064-0x4066; claim bits use 0x4067,0x4068,0x406A; daily bits use 0x406B-0x406E,0x4070. These previously unused route-state variables are now reserved. FLAG_TEMP_12 controls the sole interior item actor. No global pickup flags or Plate flags are reset.

Native tests use disposable saves, never the user's battery. They cover all crystal identities and reused interiors, normal route interaction and exits, real SOS introduction/helper arrival, capture blocks, reward scripts, independent receipt boundaries, daily limits, save/reload, and flee/loss retries. Existing Plate guardian and random SOS tests are retained. Reports include the tested ROM hash.
