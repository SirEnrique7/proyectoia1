@echo off
REM Script para crear y preparar .venv en Windows (cmd)
REM Uso: scripts\setup_venv.bat  or scripts\setup_venv.bat recreate

IF "%1"=="recreate" (
  rmdir /s /q .venv
) ELSE (
  if exist .venv (
    echo .venv ya existe. Usa 'recreate' para recrearlo.
    goto :activate
  )
)

echo Creando entorno virtual .venv...
python -m venv .venv
IF %ERRORLEVEL% NEQ 0 (
  echo Error: no se pudo crear el entorno virtual. Asegurate de tener Python en PATH.
  exit /b 1
)

call .venv\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt

a:activate
echo Listo. Activar con: .venv\Scripts\activate.bat
pause
