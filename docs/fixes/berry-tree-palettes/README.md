# Berry-tree palette repair

The tree artwork uses indexed colours from its own PNG palette. Only the first ten berry types had matching palettes installed; later types fell back to NPC palettes. That fallback also indexed a palette list whose order had changed after custom assets were added, so it could select unrelated exhibit/item colours. Razz trees consequently resembled bare branches.

All 69 berry mappings (including the default) now reference the appropriate palette for their tree sheet. The 45 distinct sheets retain distinct tags; berry types sharing a sheet also share its palette. Dirt and sprout stages resolve their original NPC palette by tag rather than relying on list positions. No artwork, berry yield, growth timers or save layout changed.

Validation: full ROM build passed. Native mGBA integration in `tools/la_world/storage/test_berry_tree_palettes.py` passed 480 checks: startup, Route 111 trees spawning, and all 68 plantable berry types across seven growth stages, checking both palette identity and all sixteen colour entries. The test uses a disposable battery. `fixed_razz.png` shows native Route 111 rendering; `legacy_razz.png` recreates the previous fallback in emulator RAM for comparison. See `validation.json` for results and ROM hash.
