@echo off
cd /d "%~dp0"
title Semak Saluran
where python >nul 2>nul
if %errorlevel%==0 (python proxy_server.py --check & goto end)
where py >nul 2>nul
if %errorlevel%==0 (py proxy_server.py --check & goto end)
echo Python belum dipasang. Pasang dari https://www.python.org/downloads/
:end
pause
