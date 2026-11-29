param([string]$NativeFixtures)
Set-StrictMode -Version Latest
$ErrorActionPreference='Stop'
Import-Module (Join-Path $PSScriptRoot 'SaveProfiles.psm1') -Force
$checks=New-Object Collections.Generic.List[object]
function Check([string]$Name,[bool]$Passed) {
    $checks.Add([pscustomobject]@{test=$Name;passed=$Passed})
    if (!$Passed) {throw "FAILED: $Name"}
}
$temp=Join-Path $env:TEMP ('LegendsAwakeningProfileTests\'+[Guid]::NewGuid().ToString('N'))
[IO.Directory]::CreateDirectory($temp) | Out-Null
$p=Get-ProfilePaths $temp
[IO.File]::WriteAllBytes($p.Rom,[byte[]](1,2,3,4))
$romHash=Get-ProfileHash $p.Rom
$one=New-Object byte[] 131088
for ($i=0;$i -lt $one.Length;$i++) {$one[$i]=($i*31)%256}
[IO.File]::WriteAllBytes($p.Active,$one)
$original=Get-ProfileHash $p.Active
# Production guard is exercised before replacing it only inside this test process.
if (@(Get-Process -Name 'mGBA','mgba-qt' -ErrorAction SilentlyContinue).Count) {
    $blocked=$false
    try {Initialize-SaveProfiles $temp | Out-Null} catch {$blocked=$_.Exception.Message -like '*close mGBA*'}
    Check 'running_emulator_blocks_switch' $blocked
    Check 'blocked_switch_preserves_active' ((Get-ProfileHash $p.Active) -eq $original)
    Check 'blocked_switch_creates_no_profile_state' (!(Test-Path -LiteralPath $p.State))
}
& (Get-Module SaveProfiles) {function script:Assert-EmulatorClosed {}}
Initialize-SaveProfiles $temp | Out-Null
$slot1=Join-Path $p.Data 'Slot1.sav'
$slot2=Join-Path $p.Data 'Slot2.sav'
Check 'migration_preserves_active_bytes' ((Get-ProfileHash $p.Active) -eq $original)
Check 'migration_copies_current_save_to_slot1' ((Get-ProfileHash $slot1) -eq $original)
Select-SaveProfile $temp 2 | Out-Null
$blank=[IO.File]::ReadAllBytes($p.Active)
Check 'slot2_starts_with_empty_flash' (($blank.Length -eq 131072) -and (($blank | Where-Object {$_ -ne 255} | Measure-Object).Count -eq 0))
$two=[byte[]]$blank.Clone();$two[100]=42;$two[50000]=91
[IO.File]::WriteAllBytes($p.Active,$two)
$twoHash=Get-ProfileHash $p.Active
Sync-SaveProfile $temp
Check 'slot2_archive_receives_its_progress' ((Get-ProfileHash $slot2) -eq $twoHash)
Check 'slot2_prior_archive_has_backup' (Test-Path -LiteralPath ($slot2+'.bak'))
Select-SaveProfile $temp 1 | Out-Null
Check 'switch_back_restores_original_slot1' ((Get-ProfileHash $p.Active) -eq $original)
$one[200]=88
[IO.File]::WriteAllBytes($p.Active,$one)
$oneHash=Get-ProfileHash $p.Active
Select-SaveProfile $temp 2 | Out-Null
Check 'slot1_edits_do_not_change_slot2' ((Get-ProfileHash $p.Active) -eq $twoHash)
Check 'slot1_progress_archived' ((Get-ProfileHash $slot1) -eq $oneHash)
Check 'slot1_backup_keeps_previous_save' ((Get-ProfileHash ($slot1+'.bak')) -eq $original)
$pending=[ordered]@{Version=1;FromSlot=2;ToSlot=1;FromHash=$twoHash;ToHash=$oneHash}
$pending | ConvertTo-Json | Set-Content -LiteralPath $p.Pending -Encoding UTF8
[IO.File]::WriteAllBytes($p.Active,[IO.File]::ReadAllBytes($slot1))
$state=Initialize-SaveProfiles $temp
Check 'interrupted_activation_recovers_target_slot' ($state.ActiveSlot -eq 1)
Check 'recovered_switch_keeps_both_archives' (((Get-ProfileHash $slot1) -eq $oneHash) -and ((Get-ProfileHash $slot2) -eq $twoHash))
$pending=[ordered]@{Version=1;FromSlot=1;ToSlot=2;FromHash=$oneHash;ToHash=$twoHash}
$pending | ConvertTo-Json | Set-Content -LiteralPath $p.Pending -Encoding UTF8
$state=Initialize-SaveProfiles $temp
Check 'interrupted_before_activation_keeps_source' ($state.ActiveSlot -eq 1)
$pending | ConvertTo-Json | Set-Content -LiteralPath $p.Pending -Encoding UTF8
$ambiguous=[IO.File]::ReadAllBytes($p.Active);$ambiguous[300]=17
[IO.File]::WriteAllBytes($p.Active,$ambiguous)
$ambiguousHash=Get-ProfileHash $p.Active
$blocked=$false
try {Initialize-SaveProfiles $temp | Out-Null} catch {$blocked=$true}
Check 'ambiguous_switch_fails_closed' $blocked
Check 'ambiguous_active_bytes_preserved' ((Get-ProfileHash $p.Active) -eq $ambiguousHash)
Check 'ambiguous_switch_preserves_archives' (((Get-ProfileHash $slot1) -eq $oneHash) -and ((Get-ProfileHash $slot2) -eq $twoHash))
[IO.File]::Delete($p.Pending)
[IO.File]::WriteAllBytes($p.Active,[IO.File]::ReadAllBytes($slot1))
[IO.File]::WriteAllBytes($slot2,[byte[]](1,2,3))
$blocked=$false
try {Select-SaveProfile $temp 2 | Out-Null} catch {$blocked=$true}
Check 'invalid_target_is_rejected' $blocked
Check 'invalid_target_does_not_replace_active' ((Get-ProfileHash $p.Active) -eq $oneHash)
Check 'ROM_unchanged' ((Get-ProfileHash $p.Rom) -eq $romHash)
$args1=@(Get-ProfileLaunchArguments $temp 1)
$args2=@(Get-ProfileLaunchArguments $temp 2)
Check 'launcher_forces_expected_battery_directory' ($args1[1] -eq ('"savegamePath='+$p.Root+'"'))
Check 'save_states_are_separate_per_profile' ($args1[3] -ne $args2[3])
Check 'automatic_state_loading_is_disabled' (($args1 -contains 'autoload=0') -and ($args2 -contains 'autoload=0'))
Check 'both_profiles_use_the_same_main_ROM' ($args1[-1] -eq $args2[-1])
if ($NativeFixtures) {
    $native=Join-Path $temp 'Native'
    [IO.Directory]::CreateDirectory($native) | Out-Null
    $np=Get-ProfilePaths $native
    [IO.File]::WriteAllBytes($np.Rom,[byte[]](1,2,3,4))
    Copy-Item -LiteralPath (Join-Path $NativeFixtures 'Slot1.sav') -Destination $np.Active
    Initialize-SaveProfiles $native | Out-Null
    Select-SaveProfile $native 2 | Out-Null
    Copy-Item -LiteralPath (Join-Path $NativeFixtures 'Slot2.sav') -Destination $np.Active -Force
    Sync-SaveProfile $native
    Select-SaveProfile $native 1 | Out-Null
    Check 'native_slot1_activates_verbatim' ((Get-ProfileHash $np.Active) -eq (Get-ProfileHash (Join-Path $NativeFixtures 'Slot1.sav')))
    Copy-Item -LiteralPath $np.Active -Destination (Join-Path $NativeFixtures 'RestoredSlot1.sav') -Force
    Select-SaveProfile $native 2 | Out-Null
    Check 'native_slot2_activates_verbatim' ((Get-ProfileHash $np.Active) -eq (Get-ProfileHash (Join-Path $NativeFixtures 'Slot2.sav')))
    Copy-Item -LiteralPath $np.Active -Destination (Join-Path $NativeFixtures 'RestoredSlot2.sav') -Force
}
[pscustomobject]@{checks=$checks;temporary_root=$temp;real_save_modified=$false} | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $temp 'validation.json') -Encoding UTF8
Write-Output "PASS $($checks.Count) profile checks"
Write-Output (Join-Path $temp 'validation.json')
