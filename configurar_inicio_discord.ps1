#requires -Version 5.1
param([switch]$Desactivar)

$ErrorActionPreference = 'Stop'
$watch = Join-Path $PSScriptRoot 'vigilar_discord.ps1'
$startup = [Environment]::GetFolderPath('Startup')
$link = Join-Path $startup 'EmiNeko con Discord.lnk'
if ($Desactivar) {
    if (Test-Path -LiteralPath $link) { Remove-Item -LiteralPath $link }
    Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" |
        Where-Object { $_.CommandLine -and $_.CommandLine.Contains('"' + $watch + '"') } |
        ForEach-Object { Stop-Process -Id $_.ProcessId -ErrorAction SilentlyContinue }
    Write-Output 'Inicio con Discord desactivado.'
    exit
}
if (!(Test-Path -LiteralPath (Join-Path $PSScriptRoot '.venv\Scripts\python.exe') -PathType Leaf)) {
    throw 'Ejecuta instalar.bat primero.'
}
$ps = Join-Path $PSHOME 'powershell.exe'
$argsWatch = '-NoProfile -NonInteractive -WindowStyle Hidden -ExecutionPolicy Bypass -File "' + $watch + '"'
$shell = New-Object -ComObject WScript.Shell
$shortcut = $shell.CreateShortcut($link)
$shortcut.TargetPath = $ps
$shortcut.Arguments = $argsWatch
$shortcut.WorkingDirectory = $PSScriptRoot
$shortcut.Description = 'Inicia EmiNeko cuando se abre Discord en Windows.'
$shortcut.Save()
Start-Process -FilePath $ps -ArgumentList $argsWatch -WindowStyle Hidden
Write-Output 'Inicio con Discord activado para tu usuario de Windows.'
