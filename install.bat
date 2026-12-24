@echo off
REM Double-click wrapper for install.ps1 (bypasses the default execution policy for this one script).
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0install.ps1" %*
if errorlevel 1 pause
