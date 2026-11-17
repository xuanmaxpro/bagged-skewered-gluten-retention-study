param(
    [string]$Tectonic = "tectonic"
)

$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
$paperDir = Join-Path $root "paper"
$buildDir = Join-Path $root "build"
$cacheDir = Join-Path $root ".cache\tectonic"
$source = Join-Path $paperDir "main.tex"
$output = Join-Path $paperDir "袋装竹签面筋脱签机理与防脱结构设计研究.pdf"

New-Item -ItemType Directory -Path $buildDir -Force | Out-Null
New-Item -ItemType Directory -Path $cacheDir -Force | Out-Null
$env:TECTONIC_CACHE_DIR = $cacheDir

Push-Location $root
try {
    & $Tectonic --keep-logs --outdir $buildDir $source
    if ($LASTEXITCODE -ne 0) {
        throw "Tectonic exited with code $LASTEXITCODE"
    }

    Copy-Item -LiteralPath (Join-Path $buildDir "main.pdf") -Destination $output -Force
    Write-Host "PDF written to $output"
}
finally {
    Pop-Location
}
