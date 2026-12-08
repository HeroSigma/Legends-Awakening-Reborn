# Cable-car access, summit guards and Blue staging

Route 112's two entrance grunts now stand on the two cable-car doorway tiles instead of away from the entrance. Their existing hide flag still grants access at the authored story milestone. The station attendant checks the same flag before offering boarding, covering saves already inside the previously accessible station.

The upper stair guard and Tabitha face south and use a four-tile trainer sight range. They retain their existing trainer battles and defeated flags; native sight still respects cliffs and blocked terrain. Blue faces the aligned player while recognizing the Rocket uniforms rather than turning west during the message.

No rescue consequence branch was implemented. May's current healing and the Wally/Fiery Path/past-Silph rescue remain intact. `rescue-choice-proposal.md` records the user's proposed alternate outcome and its required continuity work.

Validation: ROM build passed; 12 native access/sight checks passed, including both locked door collisions, refusal to board from inside the locked station, authorized entry, and automatic trainer battles from clear approaches. The existing Chimney alliance regression passed 112 checks, covering the gauntlet, backup arrival, summit aftermath, west entrance and battle recovery. Tests used disposable batteries. See `validation.json` for the tested ROM hash.
