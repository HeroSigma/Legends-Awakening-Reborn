# First playable raid trial

Development branch: feature/max-raid-foundation. Packaged only as Legend Test.gba.
The main release ROM and both existing battery saves are preserved.

In Dewford, interact with the small breakable-rock graphic at (10,12), northwest
of the fisherman. This is a temporary practice marker, not the final den artwork.
Confirm to fight a level-20 Drednaw alongside Red and his shiny level-20 Pikachu.
One healthy player Pokemon is required. Entry is free. Consumable battle items
still use normal bag rules; this is not an inventory refund service.

The boss uses the native Dynamax transformation animation and Max Moves, with
its countdown disabled only for this encounter. The fourth battler is absent.
Capture and EXP are disabled in practice. Victory, defeat and retreat return to
the field script, restore the original player party and prior partner ID, and
clear the trial state. Defeat does not remove money or cause a whiteout.
No new save flags or persistent raid progress are allocated. Static EWRAM grew
by eight bytes. Battle-specific state remains isolated from SOS/Plate receipts.

A resource-pressure fault appeared in shiny stars: failure to load their sheet
could otherwise crash sprite creation and stall battle entry. Optional stars
now skip on missing tiles and individual allocation failure; task completion
still advances for failed stars. Pikachu retains its shiny identity.

Validation:
- Production build succeeds (ROM 33,390,872 bytes; static EWRAM 257,324 bytes).
- Real multi-battle loads Lucario/Drednaw/Pikachu plus one absent enemy slot.
- Victory fixture uses normal battle resolution after setting boss HP to one;
  all 600 bytes of the original player party match after restoration.
- Natural defeat fixture: level-2 Zigzagoon and Pikachu lose to Drednaw with
  attack-only test moves. Party, money and partner ID are preserved; SOS stays
  inactive and capture restrictions clear afterward.
- Duration fixture keeps boss HP topped up so four turns can be observed;
  Dynamax is still active and capture remains blocked.
- Actual rock interaction: decline releases control; acceptance starts battle;
  completed encounter resumes the field script and releases movement.
- All 24 prior water/transition checks pass.

This is a battle prototype. Shields, extra boss actions, star/rank tables,
partner selection, post-victory capture, payout transactions, daily den state,
Wishing Piece use, Mushroom service and final overworld artwork are not yet
implemented. Do not distribute world dens or call the full raid system complete.
