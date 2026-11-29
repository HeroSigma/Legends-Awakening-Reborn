Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
function Get-ProfilePaths {
    param([Parameter(Mandatory)][string]$Root)
    $base = [IO.Path]::GetFullPath($Root)
    $data = Join-Path $base 'SaveProfiles\Data'
    [pscustomobject]@{Root=$base;Rom=(Join-Path $base 'Legends-Awakening-Reborn.gba');Active=(Join-Path $base 'Legends-Awakening-Reborn.sav');Data=$data;State=(Join-Path $data 'active-profile.json');Pending=(Join-Path $data 'pending-switch.json')}
}
function Assert-EmulatorClosed {
    if (@(Get-Process -Name 'mGBA','mgba-qt' -ErrorAction SilentlyContinue).Count) {
        throw 'Save your game, close mGBA, then choose a slot. No save files were switched.'
    }
}
function Get-ProfileHash {
    param([string]$Path)
    if (!(Test-Path -LiteralPath $Path -PathType Leaf)) {return $null}
    (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash
}
function Read-ProfileBytes {
    param([string]$Path)
    $bytes = [IO.File]::ReadAllBytes($Path)
    if ($bytes.Length -lt 131072 -or $bytes.Length -gt 135168) {throw "Unexpected save size in $Path. The file was left untouched."}
    return ,$bytes
}
function Write-ProfileAtomic {
    param([string]$Path,[byte[]]$Bytes)
    $temp=$Path+'.'+[Guid]::NewGuid().ToString('N')+'.tmp'
    try {
        [IO.File]::WriteAllBytes($temp,$Bytes)
        if ([IO.File]::Exists($Path)) {[IO.File]::Replace($temp,$Path,$Path+'.bak',$true)}
        else {[IO.File]::Move($temp,$Path)}
    } finally {
        if ([IO.File]::Exists($temp)) {[IO.File]::Delete($temp)}
    }
}
function Write-ProfileJson {
    param([string]$Path,$Value)
    Write-ProfileAtomic $Path ([Text.Encoding]::UTF8.GetBytes(($Value | ConvertTo-Json -Depth 8)))
}
function Get-SlotPath {
    param($Paths,[ValidateSet(1,2)][int]$Slot)
    Join-Path $Paths.Data ("Slot{0}.sav" -f $Slot)
}
function Read-ProfileState {
    param($Paths)
    $state=Get-Content -LiteralPath $Paths.State -Raw | ConvertFrom-Json
    if ($state.Version -ne 1 -or $state.ActiveSlot -notin @(1,2)) {throw 'Invalid profile state. Save files were not switched.'}
    $state
}
function Repair-PendingProfileSwitch {
    param($Paths)
    if (!(Test-Path -LiteralPath $Paths.Pending)) {return}
    $pending=Get-Content -LiteralPath $Paths.Pending -Raw | ConvertFrom-Json
    if ($pending.Version -ne 1 -or $pending.FromSlot -notin @(1,2) -or $pending.ToSlot -notin @(1,2)) {throw 'Invalid pending switch. Save files were not changed.'}
    $hash=Get-ProfileHash $Paths.Active
    if ($hash -eq $pending.ToHash) {$slot=$pending.ToSlot}
    elseif ($hash -eq $pending.FromHash) {$slot=$pending.FromSlot}
    else {throw 'An interrupted switch was found and the active save has since changed. Keep all files and recover from SaveProfiles\Data before switching.'}
    Write-ProfileJson $Paths.State ([ordered]@{Version=1;ActiveSlot=$slot})
    [IO.File]::Delete($Paths.Pending)
}
function Initialize-SaveProfiles {
    param([Parameter(Mandatory)][string]$Root)
    Assert-EmulatorClosed
    $p=Get-ProfilePaths $Root
    if (!(Test-Path -LiteralPath $p.Rom -PathType Leaf)) {throw 'The main ROM was not found beside the launcher.'}
    [IO.Directory]::CreateDirectory($p.Data) | Out-Null
    if (!(Test-Path -LiteralPath $p.State)) {
        $slot1=Get-SlotPath $p 1
        if (Test-Path -LiteralPath (Get-SlotPath $p 2)) {throw 'Profile files exist without their state file. Restore active-profile.json.bak before switching.'}
        if (Test-Path -LiteralPath $p.Active) {$bytes=Read-ProfileBytes $p.Active}
        else {
            $bytes=New-Object byte[] 131072
            for ($i=0;$i -lt $bytes.Length;$i++) {$bytes[$i]=255}
        }
        if (Test-Path -LiteralPath $slot1) {
            if ((Get-ProfileHash $slot1) -ne (Get-ProfileHash $p.Active)) {throw 'Slot 1 and the active save differ after incomplete setup. Both files were preserved.'}
        } else {Write-ProfileAtomic $slot1 $bytes}
        if (!(Test-Path -LiteralPath $p.Active)) {Write-ProfileAtomic $p.Active $bytes}
        Write-ProfileJson $p.State ([ordered]@{Version=1;ActiveSlot=1})
    }
    Repair-PendingProfileSwitch $p
    $state=Read-ProfileState $p
    if (!(Test-Path -LiteralPath (Get-SlotPath $p $state.ActiveSlot))) {throw 'The current profile archive is missing. No files were switched.'}
    $state
}
function Sync-SaveProfile {
    param([Parameter(Mandatory)][string]$Root)
    Assert-EmulatorClosed
    $p=Get-ProfilePaths $Root
    $state=Read-ProfileState $p
    if (Test-Path -LiteralPath $p.Pending) {throw 'Recover the pending switch before syncing.'}
    $bytes=Read-ProfileBytes $p.Active
    $archive=Get-SlotPath $p $state.ActiveSlot
    if ((Get-ProfileHash $archive) -ne (Get-ProfileHash $p.Active)) {Write-ProfileAtomic $archive $bytes}
}
function Select-SaveProfile {
    param([Parameter(Mandatory)][string]$Root,[Parameter(Mandatory)][ValidateSet(1,2)][int]$Slot)
    $state=Initialize-SaveProfiles $Root
    $p=Get-ProfilePaths $Root
    Sync-SaveProfile $Root
    if ($state.ActiveSlot -eq $Slot) {return $state}
    $target=Get-SlotPath $p $Slot
    if (!(Test-Path -LiteralPath $target)) {
        $blank=New-Object byte[] 131072
        for ($i=0;$i -lt $blank.Length;$i++) {$blank[$i]=255}
        Write-ProfileAtomic $target $blank
    }
    $bytes=Read-ProfileBytes $target
    $fromHash=Get-ProfileHash $p.Active
    $toHash=Get-ProfileHash $target
    Write-ProfileJson $p.Pending ([ordered]@{Version=1;FromSlot=$state.ActiveSlot;ToSlot=$Slot;FromHash=$fromHash;ToHash=$toHash})
    Write-ProfileAtomic $p.Active $bytes
    if ((Get-ProfileHash $p.Active) -ne $toHash) {throw 'Verification failed. The pending-switch file and backups were retained.'}
    Write-ProfileJson $p.State ([ordered]@{Version=1;ActiveSlot=$Slot})
    [IO.File]::Delete($p.Pending)
    Read-ProfileState $p
}
function Get-ProfileLaunchArguments {
    param([Parameter(Mandatory)][string]$Root,[Parameter(Mandatory)][ValidateSet(1,2)][int]$Slot)
    $p=Get-ProfilePaths $Root
    $states=Join-Path $p.Data ("States-Slot{0}" -f $Slot)
    [IO.Directory]::CreateDirectory($states) | Out-Null
    @('-C',('"savegamePath='+$p.Root+'"'),'-C',('"savestatePath='+$states+'"'),'-C','autoload=0',('"'+$p.Rom+'"'))
}
Export-ModuleMember -Function Get-ProfilePaths,Get-ProfileHash,Initialize-SaveProfiles,Select-SaveProfile,Sync-SaveProfile,Get-ProfileLaunchArguments
