#ifndef GUARD_LEGENDS_RAID_H
#define GUARD_LEGENDS_RAID_H
bool32 LegendsRaid_IsTrial(void);
void LegendsRaid_StartTrial(void);
bool32 LegendsRaid_TryActivateBoss(void);
void BattleSetup_StartRaidTrial(void);
bool32 LegendsRaid_CanDynamax(u32 battler);
void LegendsRaid_PrepareTeamDynamax(void);
u32 LegendsRaid_HPMultiplier(const struct Pokemon *mon);
s32 LegendsRaid_AdjustDamage(u32 attacker, u32 target, u32 move, s32 damage);
void LegendsRaid_AfterHit(u32 attacker, u32 target, u32 move, u32 hpBefore);
bool32 LegendsRaid_BlockStatus(u32 attacker, u32 target, u32 move);
bool32 LegendsRaid_TryMessage(void);
void LegendsRaid_UpdateHud(void);
void LegendsRaid_AfterChip(void);
bool32 LegendsRaid_BlockSecondary(u32 target);
bool32 LegendsRaid_AbilitySuppressed(u32 battler, u32 ability);
void LegendsRaid_RestoreScriptBattler(void);
#endif
