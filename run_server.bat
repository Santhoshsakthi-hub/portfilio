@echo off
title Portfolio — B.L Santhosh Sakthi
color 0A
echo.
echo  ================================================
echo    Portfolio — B.L Santhosh Sakthi
echo  ================================================
cd /d "%~dp0"
call venv\Scripts\activate.bat
echo  [OK] Ready!
echo  Open : http://127.0.0.1:8000/
echo  Admin: http://127.0.0.1:8000/admin/
echo  Press Ctrl+C to stop
echo  ================================================
echo.
python manage.py runserver
pause
