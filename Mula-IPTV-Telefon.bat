@echo off
cd /d "%~dp0"
title IPTV Home
where python >nul 2>nul
if %errorlevel%==0 (python proxy_server.py --lan & goto end)
where py >nul 2>nul
if %errorlevel%==0 (py proxy_server.py --lan & goto end)
echo Python belum dipasang.
echo Pasang dari https://www.python.org/downloads/ dan tandakan "Add python.exe to PATH", kemudian klik fail ini semula.
start https://www.python.org/downloads/
pause
:end
