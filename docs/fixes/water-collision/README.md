# Water collision and trainer transition repair

Scanned 1,432 registered layouts using the linked tileset attributes. Repaired 12,677 passable water cells in 58 layouts to Surf elevation 1. Underwater maps were exempt; metatile IDs, collision bits, bridge behaviors and all other cells are unchanged. The repair receipt records every original cell. The post-build audit reports zero remaining candidates.

Player movement now also rejects surfable deep-water behavior unless Surfing or underwater. This covers wildcard shore elevations and stale map-view elevations in existing saves without clearing saved map changes. Shallow water, puddles and bridges retain their behavior.

The Route 110 screenshot points to the Pokeball-trail transition allocation. Optional trails now skip safely on sprite exhaustion and remove only their own active-effect entry. This does not raise sprite limits or disable assertions elsewhere.

Validation: successful production build; 24 isolated native emulator checks for walking/cycling rejection, Surf/Dive collision preservation, bridge/shallow-water behavior and saturated transition cleanup; byte-for-byte comparison verifies elevation-only layout changes. The full Youngster battle has not been replayed in the user's save.
