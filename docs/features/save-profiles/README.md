# Two complete save-file profiles

The user chose two external save-file profiles to retain the 60-box option and both native recovery generations. This does not add an in-game file-select menu or alter the ROM's save format.

## Capacity finding

The standard Flash1M save is 131,072 bytes. The current full collection generation uses 65,135 of its 65,152 available payload bytes: only 17 bytes remain. Two playthroughs with two full recovery generations would require four 16-sector banks (262,144 physical bytes). Increasing the file length does not add a supported Flash bank to stock mGBA. The audit receipt is capacity.json.

Primary references:
- https://github.com/mgba-emu/mgba/blob/master/include/mgba/internal/gba/memory.h
- https://github.com/mgba-emu/mgba/blob/master/src/gba/savedata.c

## Player workflow

1. Save using the game's Save command, then close mGBA.
2. Run Legends Awakening - Save Slots.cmd beside the usual ROM.
3. Choose Slot 1 or Slot 2. First use archives the current battery save as Slot 1; Slot 2 starts empty.
4. Play the same ROM normally. Set difficulty in that playthrough's in-game Options.
5. Save in-game and close mGBA. The launcher archives the active file and returns to slot selection.

The launcher remains running while mGBA is open. Existing save states are not a substitute for an in-game save before the first migration. Old shared states are not imported.

## Files and protection

The permanent ROM stays Legends-Awakening-Reborn.gba. Its paired .sav is the active playthrough. Inactive profiles are stored at SaveProfiles/Data/Slot1.sav and Slot2.sav, including RTC metadata and the game's internal recovery banks. They are copied byte-for-byte, not decoded or repacked. The state file identifies which profile is active.

Switches first sync the outgoing save, write a transaction record, atomically replace the active file and commit profile state. Interrupted switches are resolved by known file hashes. An ambiguous modified file stops switching rather than being assigned to an arbitrary profile. Prior archive/active/state copies remain as .bak files.

The launcher refuses to switch or sync while any mGBA process is open. A per-root named mutex prevents duplicate launchers. The migration does not erase or overwrite the existing active save. Installation itself only copies launcher files; migration is deferred until the first slot choice with mGBA closed.

Per-launch -C options keep battery data in the expected ROM folder, separate save-state directories for the two profiles, and disable automatic state loading. This prevents the user's existing global autoload setting from resuming another playthrough. The emulator's global preferences are not edited.

Primary command-line/config references:
- https://github.com/mgba-emu/mgba/blob/master/src/feature/commandline.c
- https://github.com/mgba-emu/mgba/blob/master/include/mgba/core/config.h

## Installation and maintenance

Copy Launcher.ps1 and SaveProfiles.psm1 into SaveProfiles beside the ROM. Copy the .cmd entry point beside the ROM. config.json contains EmulatorPath (installed here as C:/Program Files/mGBA/mGBA.exe).

Keep SaveProfiles/Data and the active paired save intact during future ROM/launcher updates. Do not reset active-profile.json or replace profile saves with release files. Never switch profiles while bypassing the emulator-closed guard. If recovery refuses an ambiguous transaction, preserve all files and backups before diagnosing it.

## Verification

Windows tests exercise migration, two-way switching, backups, interrupted writes, ambiguity refusal, malformed targets, the live emulator guard, launch arguments and state isolation. Two independent native mGBA fixtures use different protagonists, parties and Normal/Hard settings, each with 60 boxes and a Pokemon in box 60. After switching through the Windows manager, the game loads both files correctly. Damaging each newest generation recovers the prior generation inside that same profile.

Tests use temporary synthetic/native saves only. The user's ROM and save are not loaded into test emulators or modified by installation. The existing in-game difficulty implementation is reused; no new difficulty modes are introduced.
