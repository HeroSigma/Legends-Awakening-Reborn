# Restore the cable blockade when continuing an older save

Normal Continue restores both live object events and cached object templates from the battery. The previous Route 112 fix updated fresh map entry but did not reposition guards already stored at the old coordinates. This explains why they remained below the entrance in an existing save.

After `LoadObjectEvents`, a narrow correction now takes the two guard positions from the current Route 112 map definitions and repairs both actor coordinates and cached templates before sprites are recreated. It runs only on Route 112 while the existing access-unlock flag is unset. Authorized access remains untouched; no progress flags or player data are reset. No save layout changes.

Validation: full ROM build passed. Native test `tools/la_world/story/test_saved_cable_blockade.py` passed 15 checks, explicitly saving the old actor/template positions and exercising the actual object restore routine for locked and unlocked cases, plus repeat-load stability. The access/sight regression passed another 12 checks. Tests used disposable batteries; see the reports for the tested ROM hash.
