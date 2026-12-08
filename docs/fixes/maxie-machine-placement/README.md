# Maxie at the summit machine

Maxie now stands at (14, 6), one tile closer to the machine at (15, 6), facing its controls. The tile is walkable and the machine's interaction remains unchanged. Continue updates older active summit saves to the current map position and facing before sprites are recreated; it does not restore Maxie after his defeat or after the Magma actors are hidden.

Archie's west-side approach/exit gains one horizontal step to meet the new interaction position. For a south-side interaction, the player shifts back to the existing aftermath anchor during the black-screen transition, preventing Red from arriving on the player's tile. Existing north-side Archie staging, story flags, rewards and aftermath continue normally.

Tabitha was explicitly cancelled and remains unchanged. The generated draft was kept only in internal working files; no Tabitha graphics, palettes or assignments were installed.

Validation: full ROM build passed. The placement test passed 13 native mGBA checks, covering fresh positioning/facing, old saved positions, the defeated-state guard and a complete battle/aftermath from the west side. The Chimney alliance regression passed 112 checks, including the normal south interaction and complete summit aftermath. Tests used disposable batteries. See `validation.json` for the tested ROM hash; `maxie_at_controls.png` shows the new position.
