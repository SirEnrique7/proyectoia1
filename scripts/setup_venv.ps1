Param(
    [switch]$Recreate
)

# Script para crear y preparar el entorno virtual .venv
# Uso: .\scripts\setup_venv.ps1    (o ejecutar con -Recreate para forzar recreación)

if (Test-Path ".venv" -PathType Container) {
    if (-not $Recreate) {
        Write-Host ".venv ya existe. Ejecuta con -Recreate para recrearlo." -ForegroundColor Yellow
        exit 0
    }
    Remove-Item -Recurse -Force ".venv"
}

Write-Host "Creando entorno virtual .venv..."
python -m venv .venv
if ($LASTEXITCODE -ne 0) {
    Write-Error "No se pudo crear el entorno virtual. Asegúrate de tener Python en PATH."
    exit 1
}

Write-Host "Activando entorno y instalando dependencias..."
# Intentamos activar en la sesión actual. Si la política de ejecución bloquea, puedes ejecutar el script con: powershell -ExecutionPolicy Bypass -File .\\scripts\\setup_venv.ps1
try {
    . .\.venv\Scripts\Activate.ps1
} catch {
    Write-Warning "No se pudo activar automáticamente. Ejecuta: . .\\.venv\\Scripts\\Activate.ps1 (o usa ExecutionPolicy Bypass)"
}

pip install --upgrade pip
pip install -r requirements.txt

Write-Host "Listo. Activa el entorno con: . .\\.venv\\Scripts\\Activate.ps1" -ForegroundColor Green
