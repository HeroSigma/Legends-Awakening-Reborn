param([string]$Root = (Split-Path -Parent $PSScriptRoot),[string]$PreviewPath)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
Import-Module (Join-Path $PSScriptRoot 'SaveProfiles.psm1') -Force
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
[Windows.Forms.Application]::EnableVisualStyles()
$Root=[IO.Path]::GetFullPath($Root)
$hash=[Security.Cryptography.SHA256]::Create()
$token=[BitConverter]::ToString($hash.ComputeHash([Text.Encoding]::UTF8.GetBytes($Root.ToLowerInvariant()))).Replace('-','')
$hash.Dispose()
$mutex=New-Object Threading.Mutex($false,('Local\LegendsAwakeningProfiles_'+$token))
if (!$mutex.WaitOne(0)) {
    [Windows.Forms.MessageBox]::Show('The save-slot launcher is already running.','Legends Awakening') | Out-Null
    exit
}
try {
    $configPath=Join-Path $PSScriptRoot 'config.json'
    $emulator=if (Test-Path -LiteralPath $configPath) {(Get-Content -LiteralPath $configPath -Raw | ConvertFrom-Json).EmulatorPath} else {'C:\Program Files\mGBA\mGBA.exe'}
    $form=New-Object Windows.Forms.Form
    $form.Text='Legends Awakening - Save Slots'
    $form.ClientSize=New-Object Drawing.Size(490,270)
    $form.StartPosition='CenterScreen'
    $form.FormBorderStyle='FixedDialog'
    $form.MaximizeBox=$false
    $form.BackColor=[Drawing.Color]::FromArgb(24,39,48)
    $form.ForeColor=[Drawing.Color]::WhiteSmoke
    $form.Font=New-Object Drawing.Font('Segoe UI',10)
    $title=New-Object Windows.Forms.Label
    $title.Text='Choose your adventure'
    $title.Font=New-Object Drawing.Font('Segoe UI',17,[Drawing.FontStyle]::Bold)
    $title.SetBounds(24,18,440,38)
    $form.Controls.Add($title)
    $help=New-Object Windows.Forms.Label
    $help.Text='Each slot keeps its own progress and difficulty.'+[Environment]::NewLine+'Save in-game and close mGBA before switching.'
    $help.SetBounds(25,63,440,50)
    $form.Controls.Add($help)
    foreach ($slot in @(1,2)) {
        $button=New-Object Windows.Forms.Button
        $button.Tag=$slot
        $button.Text="SLOT $slot"
        $button.SetBounds((25+($slot-1)*225),129,215,64)
        $button.BackColor=[Drawing.Color]::FromArgb(50,121,132)
        $button.ForeColor=[Drawing.Color]::White
        $button.FlatStyle='Flat'
        $button.Add_Click({
            $slot=[int]$this.Tag
            try {
                $form.Enabled=$false
                if (!(Test-Path -LiteralPath $emulator -PathType Leaf)) {throw 'mGBA was not found. Update SaveProfiles\config.json with its installed location.'}
                Select-SaveProfile -Root $Root -Slot $slot | Out-Null
                $form.Hide()
                $launchArgs=Get-ProfileLaunchArguments -Root $Root -Slot $slot
                $process=Start-Process -FilePath $emulator -ArgumentList $launchArgs -PassThru -WindowStyle Normal
                $process.WaitForExit()
                Sync-SaveProfile -Root $Root
            } catch {
                [Windows.Forms.MessageBox]::Show($_.Exception.Message,'Legends Awakening save slots') | Out-Null
            } finally {
                $form.Enabled=$true
                $form.Show()
                $form.Activate()
            }
        })
        $form.Controls.Add($button)
    }
    $note=New-Object Windows.Forms.Label
    $note.Text='First use: your current save becomes Slot 1.'
    $note.SetBounds(25,213,440,35)
    $form.Controls.Add($note)
    if ($PreviewPath) {
        $form.ShowInTaskbar=$false
        $form.Opacity=0
        $form.Show()
        [Windows.Forms.Application]::DoEvents()
        $bitmap=New-Object Drawing.Bitmap($form.Width,$form.Height)
        $form.DrawToBitmap($bitmap,(New-Object Drawing.Rectangle(0,0,$form.Width,$form.Height)))
        $bitmap.Save([IO.Path]::GetFullPath($PreviewPath),[Drawing.Imaging.ImageFormat]::Png)
        $bitmap.Dispose()
        $form.Dispose()
    } else {
        [void]$form.ShowDialog()
    }
} finally {
    $mutex.ReleaseMutex()
    $mutex.Dispose()
}
