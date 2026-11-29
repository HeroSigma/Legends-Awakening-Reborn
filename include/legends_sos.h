#ifndef GUARD_LEGENDS_SOS_H
#define GUARD_LEGENDS_SOS_H
bool32 LegendsSOS_IsActive(void);
bool32 LegendsSOS_IsGuardian(void);
bool32 LegendsSOS_TryPrepareWild(void);
u32 LegendsSOS_GetCallChance(void);
bool32 LegendsSOS_TryCall(void);
void LegendsSOS_StartGuardian(void);
u32 LegendsSOS_StartGrotto(u32 site, u32 guardian, u32 ally, u32 level);
void LegendsSOS_Finish(void);
void LegendsSOS_PrepareMeadow(void);
void LegendsSOS_CheckMeadow(void);
#endif
