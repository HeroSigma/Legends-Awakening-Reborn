# First arrival outside Silph

The first portal arrival now plays in this order: the player looks left/right/up and wonders where Hoopa brought them; walks four tiles west to the real sign at (29,31); reads its existing Silph Office text; jumps in place and recognizes Kanto; tries calling May and Red; hears the failed call; and is approached by the entrance Rocket grunt from (34,31).

The grunt stops beside the player at (30,32) and starts a normal trainer battle using the existing scoped Rocket profile 1. After the player wins, the grunt radios an intruder warning, the lockdown announcement follows, and the grunt retreats to the original post so the path to Silph remains clear. The player resolves to find Wally. Later optional guard dialogue acknowledges the alarm rather than sleeping through it.

The existing arrival receipt now records completion after victory. A loss uses the normal blackout flow and leaves the arrival pending for a retry. Saves that already completed the older arrival keep their progress and do not replay the new battle. No new flags, rewards, save layout or imported gameplay were added.

Validation: ROM build passed. `test_silph_arrival.py` passed 238 native mGBA checks, including font widths, each scene beat and map position, the failed call before the approach, Rocket profile selection, alarm after victory, path clearance, no replay on re-entry, blackout and retry. The complete `test_ashes_silph.py` regression passed 324 checks through the Wally rescue, admin battles, escape and followers. Both used disposable batteries. Screenshots and `validation.json` record the tested scene and ROM hash. This build also contains the previously tested Maxie placement fix.
