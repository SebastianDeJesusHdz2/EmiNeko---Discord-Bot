#requires -Version 5.1
param([switch]$UnaVez)

$ErrorActionPreference = 'Stop'
$project = $PSScriptRoot
$python = Join-Path $project '.venv\Scripts\python.exe'
$entry = Join-Path $project 'run_emineko.py'
$logs = Join-Path $project 'logs'
$names = @('Discord', 'DiscordPTB', 'DiscordCanary')
$sessionId = [Diagnostics.Process]::GetCurrentProcess().SessionId
$data = Join-Path $project 'data'
$watchStop = Join-Path $data 'vigilar-discord.detener'

function Test-DiscordAbierto {
    $clients = Get-Process -Name $names -ErrorAction SilentlyContinue
    return [bool]($clients | Where-Object SessionId -eq $sessionId)
}

function Stop-EmiNeko($process, $stopFile) {
    if (!$process) { return }
    try {
        if (!$process.HasExited) {
            [IO.File]::WriteAllText($stopFile, '')
            if (!$process.WaitForExit(30000)) {
                # El intérprete del entorno virtual puede lanzar otro proceso Python.
                & taskkill.exe /PID $process.Id /T /F 2>&1 | Out-Null
                if (!$process.WaitForExit(5000)) {
                    Add-Content -LiteralPath (Join-Path $logs 'autoarranque.err.log') -Value 'El proceso del bot tardó más de lo esperado en terminar.'
                }
            }
        }
    } finally {
        $process.Dispose()
        if (Test-Path -LiteralPath $stopFile) { Remove-Item -LiteralPath $stopFile }
    }
}

if (!(Test-Path -LiteralPath $python -PathType Leaf)) {
    throw 'Ejecuta instalar.bat antes de activar el inicio con Discord.'
}

if ($UnaVez) {
    if (Test-DiscordAbierto) { Write-Output 'Discord abierto.' } else { Write-Output 'Discord cerrado.' }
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

    New-Item -ItemType Directory -Force -Path $logs,$data | Out-Null
    $child = $null
    $childStop = Join-Path $data ('bot-' + [guid]::NewGuid().ToString('N') + '.detener')
    $retryAfter = [datetime]::MinValue
    while (!(Test-Path -LiteralPath $watchStop)) {
        $discordOpen = Test-DiscordAbierto
        if (!$discordOpen) {
            if ($child) {
                $closing = $child
                $child = $null
                Stop-EmiNeko $closing $childStop
            }
            $retryAfter = [datetime]::MinValue
        }
        if ($discordOpen -and (!$child -or $child.HasExited) -and [datetime]::UtcNow -ge $retryAfter) {
            $retryAfter = [datetime]::UtcNow.AddSeconds(45)
            try {
                if ($child) { $child.Dispose(); $child = $null }
                $arguments = '"' + $entry + '" --stop-file "' + $childStop + '"'
                $child = Start-Process -FilePath $python -ArgumentList $arguments `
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
    try {
        if ($ownsLock -and $child) { Stop-EmiNeko $child $childStop }
    } finally {
        if ($ownsLock) { $mutex.ReleaseMutex() }
        $mutex.Dispose()
    }
}
