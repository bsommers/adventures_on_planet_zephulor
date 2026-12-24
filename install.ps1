<#
.SYNOPSIS
  Installer for Adventures on Planet Zephulor -- Windows (PowerShell 5.1+).
.DESCRIPTION
  Creates .venv next to this script, installs pygame, and adds a Start Menu
  shortcut (plus an optional Desktop shortcut). No admin rights needed.
.EXAMPLE
  .\install.ps1                 # install
  .\install.ps1 -Desktop        # also create a Desktop shortcut
  .\install.ps1 -Uninstall      # remove shortcuts and .venv
#>
[CmdletBinding()]
param(
  [switch]$Desktop,
  [switch]$Uninstall,
  [string]$Python = ""
)
$ErrorActionPreference = "Stop"
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$venv = Join-Path $here ".venv"
$name = "Adventures on Planet Zephulor"
$startMenu = Join-Path ([Environment]::GetFolderPath("Programs")) "$name.lnk"
$desktopLnk = Join-Path ([Environment]::GetFolderPath("Desktop")) "$name.lnk"

if ($Uninstall) {
  Remove-Item -Force -ErrorAction SilentlyContinue $startMenu, $desktopLnk
  if (Test-Path $venv) { Remove-Item -Recurse -Force $venv }
  Write-Host "Removed shortcuts and .venv. Saved games (conf\ or ~\.zephulor) were left alone."
  return
}

# --- find Python 3.9+ ---------------------------------------------------------
function Test-Python([string[]]$cmd) {
  try {
    $exe = $cmd[0]; $rest = @($cmd | Select-Object -Skip 1)
    & $exe @rest -c "import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)" 2>$null
    return ($LASTEXITCODE -eq 0)
  } catch { return $false }
}
$candidates = @()
if ($Python) { $candidates += ,@($Python) }
$candidates += ,@("py", "-3"), ,@("python"), ,@("python3")
$pyCmd = $null
foreach ($c in $candidates) { if (Test-Python $c) { $pyCmd = $c; break } }
if (-not $pyCmd) {
  Write-Host "Python 3.9 or newer was not found." -ForegroundColor Red
  Write-Host "Install it with:  winget install Python.Python.3.12   (or https://www.python.org/downloads/)"
  Write-Host "Tick 'Add python.exe to PATH' if you use the python.org installer, then re-run this script."
  exit 1
}
$pyExe = $pyCmd[0]; $pyArgs = @($pyCmd | Select-Object -Skip 1)
Write-Host "==> Using $(& $pyExe @pyArgs --version)"

# --- venv + pygame ------------------------------------------------------------
Write-Host "==> Creating virtual environment in $venv"
& $pyExe @pyArgs -m venv $venv
if ($LASTEXITCODE -ne 0) { throw "Could not create virtual environment" }
$venvPy = Join-Path $venv "Scripts\python.exe"
$venvPyw = Join-Path $venv "Scripts\pythonw.exe"
Write-Host "==> Installing pygame"
& $venvPy -m pip install --quiet --upgrade pip
& $venvPy -m pip install --quiet -r (Join-Path $here "requirements.txt")
if ($LASTEXITCODE -ne 0) { throw "pip install failed" }
& $venvPy -c "import pygame; print('    pygame', pygame.version.ver)" | Select-Object -Last 1

# --- shortcuts ----------------------------------------------------------------
function New-Shortcut([string]$path) {
  $shell = New-Object -ComObject WScript.Shell
  $lnk = $shell.CreateShortcut($path)
  $lnk.TargetPath = $venvPyw
  $lnk.Arguments = '"' + (Join-Path $here "zephulor.py") + '"'
  $lnk.WorkingDirectory = $here
  $lnk.Description = $name
  $lnk.Save()
}
New-Shortcut $startMenu
Write-Host "==> Start Menu shortcut: $startMenu"
if ($Desktop) { New-Shortcut $desktopLnk; Write-Host "==> Desktop shortcut: $desktopLnk" }

# A console launcher is handy for seeing errors
$cmdFile = Join-Path $here "zephulor.cmd"
"@echo off`r`n`"$venvPy`" `"$(Join-Path $here 'zephulor.py')`" %*`r`n" | Set-Content -Encoding ASCII $cmdFile
Write-Host "==> Console launcher: $cmdFile"
Write-Host ""
Write-Host "Done. Start from the Start Menu or run zephulor.cmd."
Write-Host "Controls: arrows move/kneel, Z jump, X fire, ESC menu, S save, L load, P pause, Q quit."
