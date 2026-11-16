#requires -Version 5.1
param([switch]$UnaVez)

$ErrorActionPreference = 'Stop'
$project = $PSScriptRoot
$python = Join-Path $project '.venv\Scripts\python.exe'
$entry = Join-Path $project 'run_emineko.py'
$logs = Join-Path $project 'logs'
$names = @('Discord', 'DiscordPTB', 'DiscordCanary')

if (!(Test-Path -LiteralPath $python -PathType Leaf)) {
    throw 'Ejecuta instalar.bat antes de activar el inicio con Discord.'
}

if ($UnaVez) {
    $client = Get-Process -Name $names -ErrorAction SilentlyContinue
    if ($client) { Write-Output 'Discord abierto.' } else { Write-Output 'Discord cerrado.' }
    exit 0
}

# Una sola supervisión por instalación. Se libera al cerrar sesión.
$sha = [Security.Cryptography.SHA256]::Create()
$hash = [BitConverter]::ToString($sha.ComputeHash([Text.Encoding]::UTF8.GetBytes($project.ToLowerInvariant()))).Replace('-', '')
$sha.Dispose()
$mutex = New-Object Threading.Mutex($false, "Local\EmiNekoDiscord-$hash")
try {
    try { $ownsLock = $mutex.WaitOne(0) } catch [Threading.AbandonedMutexException] { $ownsLock = $true }
    if (!$ownsLock) { return }

    New-Item -ItemType Directory -Force -Path $logs | Out-Null
    $child = $null
    $retryAfter = [datetime]::MinValue
    while ($true) {
        $discordOpen = Get-Process -Name $names -ErrorAction SilentlyContinue
        if ($discordOpen -and (!$child -or $child.HasExited) -and [datetime]::UtcNow -ge $retryAfter) {
            $retryAfter = [datetime]::UtcNow.AddSeconds(45)
            try {
                if ($child) { $child.Dispose() }
                $child = Start-Process -FilePath $python -ArgumentList ('"' + $entry + '"') `
                    -WorkingDirectory $project -WindowStyle Hidden -PassThru `
                    -RedirectStandardOutput (Join-Path $logs 'autoarranque.out.log') `
                    -RedirectStandardError (Join-Path $logs 'autoarranque.err.log')
            } catch {
                Add-Content -LiteralPath (Join-Path $logs 'autoarranque.err.log') -Value $_.Exception.Message
            }
        }
        Start-Sleep -Seconds 2
    }
} finally {
    if ($ownsLock) { $mutex.ReleaseMutex() }
    $mutex.Dispose()
}
