#ifndef GUARD_LEGENDS_GROTTOS_H
#define GUARD_LEGENDS_GROTTOS_H
extern const u8 LegendsGrotto_Entrance[];
bool32 LegendsGrottos_IsEntrance(u32 base);
u32 LegendsGrottos_CurrentSite(void);
void LegendsGrottos_GuardianWon(u32 site);
void LegendsGrottos_ResetDaily(void);
void LegendsGrottos_CheckEntrance(void);
void LegendsGrottos_Enter(void);
void LegendsGrottos_Prepare(void);
void LegendsGrottos_CheckItem(void);
void LegendsGrottos_StartBattle(void);
void LegendsGrottos_Claim(void);
void LegendsGrottos_ClaimRing(void);
#endif
