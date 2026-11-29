# Overworld sprite tile reuse

Reported on Route 110: corruption moves between the follower and wild Pokemon.
A deferred frame copy can survive its tile allocation and overwrite a compressed
sheet immediately loaded into the reused space. The isolated native regression
reproduced the stale write before the repair. AllocSpriteTiles now cancels only
queued uploads overlapping its newly allocated range, preserving other requests
and their order. No sprite count or encounter tables are changed.

CreateSpriteAt also rejects missing nonzero sheet tags rather than displaying
an invalid tile address. Tag zero remains supported for the camera placeholder.

Validation: production build, native stale-copy cancellation, unrelated queued
copy preservation, missing-sheet rejection, new-game boot, three Alolan
Exeggutor together on Route 110 (screenshot), and all 24 water/transition checks.
This confirms the reproduced memory-reuse fault; further reported corruption
should still be checked rather than assumed to share this cause.
