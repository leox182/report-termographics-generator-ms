# Generador de Reportes Termograficos - Script de construccion
# Este script crea un ejecutable standalone de la aplicacion

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "   Generador de Reportes Termograficos" -ForegroundColor Cyan
Write-Host "        Construccion de Ejecutable" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# Verificar si Python esta instalado
try {
    $pythonVersion = python --version 2>&1
    if ($LASTEXITCODE -ne 0) {
        throw "Python no encontrado"
    }
    Write-Host "✅ Python encontrado: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Python no esta instalado o no esta en el PATH" -ForegroundColor Red
    Write-Host "Por favor instala Python desde https://python.org" -ForegroundColor Yellow
    Read-Host "Presiona Enter para salir"
    exit 1
}

Write-Host ""

# Verificar archivos requeridos
$requiredFiles = @("gui_app.py", "PORTADA..pdf", "equipos.csv", "requirements.txt")
$missingFiles = @()

foreach ($file in $requiredFiles) {
    if (-not (Test-Path $file)) {
        $missingFiles += $file
    }
}

if ($missingFiles.Count -gt 0) {
    Write-Host "❌ Archivos faltantes:" -ForegroundColor Red
    foreach ($file in $missingFiles) {
        Write-Host "   - $file" -ForegroundColor Red
    }
    Read-Host "Presiona Enter para salir"
    exit 1
}

Write-Host "✅ Todos los archivos requeridos encontrados" -ForegroundColor Green
Write-Host ""

# Instalar dependencias
Write-Host "📦 Instalando dependencias..." -ForegroundColor Blue
try {
    python -m pip install --upgrade pip
    if ($LASTEXITCODE -ne 0) { throw "Error actualizando pip" }
    
    python -m pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) { throw "Error instalando dependencias" }
    
    Write-Host "✅ Dependencias instaladas correctamente" -ForegroundColor Green
} catch {
    Write-Host "❌ Error instalando dependencias: $_" -ForegroundColor Red
    Read-Host "Presiona Enter para salir"
    exit 1
}

Write-Host ""

# Limpiar directorios anteriores
Write-Host "🧹 Limpiando directorios anteriores..." -ForegroundColor Blue
if (Test-Path "build") { Remove-Item -Recurse -Force "build" }
if (Test-Path "dist") { Remove-Item -Recurse -Force "dist" }
Get-ChildItem -Filter "*.spec" | Remove-Item -Force

# Construir el ejecutable
Write-Host "🔨 Construyendo ejecutable..." -ForegroundColor Blue
Write-Host "⏳ Este proceso puede tomar varios minutos..." -ForegroundColor Yellow

$pyinstallerArgs = @(
    "-m", "PyInstaller",
    "--onefile",
    "--windowed",
    "--name=GeneradorReportesTermograficos",
    "--add-data=PORTADA..pdf;.",
    "--add-data=equipos.csv;.",
    "--add-data=gui;gui",
    "--hidden-import=PIL._tkinter_finder",
    "--hidden-import=fitz",
    "--hidden-import=tkinter",
    "--hidden-import=tkinter.filedialog",
    "--hidden-import=tkinter.messagebox",
    "--hidden-import=tkinter.ttk",
    "gui_app.py"
)

try {
    & python $pyinstallerArgs
    if ($LASTEXITCODE -ne 0) { throw "PyInstaller fallo" }
    
    Write-Host ""
    Write-Host "✅ Ejecutable construido exitosamente!" -ForegroundColor Green
    Write-Host "📁 Ubicacion: dist\GeneradorReportesTermograficos.exe" -ForegroundColor Cyan
    
    # Verificar que el archivo fue creado
    $exePath = "dist\GeneradorReportesTermograficos.exe"
    if (Test-Path $exePath) {
        $fileSize = [math]::Round((Get-Item $exePath).Length / 1MB, 2)
        Write-Host "📊 Tamaño del ejecutable: $fileSize MB" -ForegroundColor Cyan
    }
    
    Write-Host ""
    Write-Host "📋 Instrucciones:" -ForegroundColor Yellow
    Write-Host "1. El ejecutable incluye todos los archivos necesarios" -ForegroundColor White
    Write-Host "2. Puedes distribuir solo el archivo .exe a tus compañeros" -ForegroundColor White
    Write-Host "3. No requiere instalacion de Python en otras maquinas" -ForegroundColor White
    Write-Host "4. El ejecutable es completamente independiente" -ForegroundColor White
    
} catch {
    Write-Host "❌ Error construyendo el ejecutable: $_" -ForegroundColor Red
    Read-Host "Presiona Enter para salir"
    exit 1
}

Write-Host ""
Write-Host "🎉 Proceso completado exitosamente!" -ForegroundColor Green
Read-Host "Presiona Enter para salir"
