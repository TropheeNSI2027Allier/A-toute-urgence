@echo off
setlocal
cd /d "%~dp0"
if not exist "python\python.exe" (
  echo Python portable absent. Lance d'abord INSTALLER.bat.
  pause
  exit /b 1
)
"python\python.exe" main.py
if errorlevel 1 pause
