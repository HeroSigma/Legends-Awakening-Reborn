# Legend Plate quest menu resource handling

The reported crash occurred while inspecting the Legend Plate quest. No Wally
story change is part of this fix.

Quest giver previews now use an optional object-sprite creation path. It checks
for a free sprite before loading graphics, declines to evict map palettes when
none are free, and uses the unchecked allocator with proper failure handling.
An unsuccessful preview releases its unused graphics/palette resources. Existing
mandatory callers retain their checked allocation behavior. The quest menu shows
an NPC label if the preview cannot fit; all quest text and controls remain usable.

The full-screen quest window occupies BG tiles 1–600, including the field
message/menu frame range. Closing it now reloads message and border graphics
before either field movement or a reward script resumes. This addresses the
shared graphics overwrite that could affect subsequent dialogue panels.

Validation: successful production build; native Kanto Route 10 fixture with the
Legend Plate quest active and every sprite slot occupied; forty details redraws,
normal close, controls restored, and exact restoration of field-frame tile bytes.
The giver preview works after pressure is removed. A separate fixture fills all
1002 free OBJ tiles, redraws forty times, verifies no palette leak, then closes
normally. Existing sprite tile-reuse regression passes. Persistent quest flags,
rewards and story scripts are unchanged.
