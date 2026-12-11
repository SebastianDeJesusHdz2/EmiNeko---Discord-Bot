#requires -Version 5.1
param([switch]$Desactivar)

$ErrorActionPreference = 'Stop'
$watch = Join-Path $PSScriptRoot 'vigilar_discord.ps1'
$startup = [Environment]::GetFolderPath('Startup')
$link = Join-Path $startup 'EmiNeko con Discord.lnk'
$data = Join-Path $PSScriptRoot 'data'
$watchStop = Join-Path $data 'vigilar-discord.detener'
$launcher = Join-Path $data 'iniciar_vigilancia.vbs'
if ($Desactivar) {
    if (Test-Path -LiteralPath $link) { Remove-Item -LiteralPath $link }
    if (Test-Path -LiteralPath $launcher) { Remove-Item -LiteralPath $launcher }
    New-Item -ItemType Directory -Force -Path $data | Out-Null
    [IO.File]::WriteAllText($watchStop, '')
    Write-Output 'Inicio con Discord desactivado. La supervisión cerrará el bot que inició.'
    exit
}
if (!(Test-Path -LiteralPath (Join-Path $PSScriptRoot '.venv\Scripts\python.exe') -PathType Leaf)) {
    throw 'Ejecuta instalar.bat primero.'
}
New-Item -ItemType Directory -Force -Path $data | Out-Null
$ps = Join-Path $PSHOME 'powershell.exe'
$wscript = Join-Path $env:SystemRoot 'System32\wscript.exe'
$argsWatch = '-NoProfile -NonInteractive -WindowStyle Hidden -ExecutionPolicy Bypass -File "' + $watch + '"'
$cmdWatch = '"' + $ps + '" ' + $argsWatch
$vbsLines = @(
    'Option Explicit',
    'Dim shell',
    'Set shell = CreateObject("WScript.Shell")',
    ('shell.CurrentDirectory = "' + $PSScriptRoot.Replace('"', '""') + '"'),
    ('shell.Run "' + $cmdWatch.Replace('"', '""') + '", 0, False')
)
[IO.File]::WriteAllText($launcher, ($vbsLines -join "`r`n") + "`r`n", [Text.Encoding]::Unicode)
$argsLauncher = '//B //NoLogo "' + $launcher + '"'
$shell = New-Object -ComObject WScript.Shell
$shortcut = $shell.CreateShortcut($link)
$shortcut.TargetPath = $wscript
$shortcut.Arguments = $argsLauncher
$shortcut.WorkingDirectory = $PSScriptRoot
$shortcut.WindowStyle = 7
$shortcut.Description = 'Inicia EmiNeko cuando se abre Discord en Windows.'
$shortcut.Save()
if (Test-Path -LiteralPath $watchStop) { Remove-Item -LiteralPath $watchStop }
Start-Process -FilePath $wscript -ArgumentList $argsLauncher -WindowStyle Hidden
Write-Output 'Inicio con Discord activado para tu usuario de Windows.'
