# Development commands for claude-agent-lab.
# Usage: .\scripts\dev.ps1 <install|lint|test|smoke>

param(
    [Parameter(Position = 0)]
    [ValidateSet("install", "lint", "test", "smoke")]
    [string]$Command
)

if (-not $Command) {
    Write-Host "Usage: .\scripts\dev.ps1 <install|lint|test|smoke>"
    exit 1
}

# Always run from the repo root, no matter where the script is invoked from.
$repoRoot = Split-Path -Parent $PSScriptRoot
Push-Location $repoRoot
try {
    switch ($Command) {
        "install" { uv sync --extra dev }
        "lint"    { uv run ruff check src scripts tests }
        "test"    { uv run pytest -q }
        "smoke"   { uv run python scripts/smoke_test.py }
    }
} finally {
    Pop-Location
}
