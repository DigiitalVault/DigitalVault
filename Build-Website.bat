@echo off
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
    py -3 build.py
) else (
    python build.py
)
if errorlevel 1 (
  echo.
  echo Build did not complete. Install Python 3 or correct the config.json error.
) else (
  echo.
  echo Done. Open site\index.html to preview. Upload only the site folder to your host.
)
pause
