@echo off
setlocal
cd /d "%~dp0"
echo ============================================
echo   Python 3.12 portable + Ursina pour Windows
echo ============================================
echo.
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0install.ps1"
if errorlevel 1 (
  echo.
  echo L'installation a echoue. Consulte le message ci-dessus.
  pause
  exit /b 1
)
echo.
echo Installation terminee. Lance START.bat.
pause
