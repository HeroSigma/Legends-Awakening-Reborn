# Use evolution held items from the Bag

Enabled the existing `I_USE_EVO_HELD_ITEMS_FROM_BAG` option. The species already have direct-item evolution entries; their item handlers were disabled. Selecting Use now opens party selection through the normal evolution-stone flow.

Supported items include Upgrade, Dubious Disc, Electirizer, Magmarizer, Protector, Reaper Cloth, Dragon Scale, Prism Scale, Sachet, Whipped Dream, Metal Coat, King's Rock, Oval Stone, Razor Claw and Razor Fang. Existing species and time-of-day conditions remain in effect. Existing held-item effects and trade/level evolution routes remain available. The normal party-menu handler consumes one item on successful use and keeps it when it has no effect.

Validation: full ROM build passed; 73 native checks passed in `tools/la_world/storage/test_direct_evolution_items.py`, using an isolated emulator battery. The native matrix verifies Bag party-selection routing, the evolution handler, preview and use targets for fourteen compatible species, wrong-item rejection, and Everstone protection. See `validation.json` for results and tested ROM hash. No user save layout or battery data changes.
