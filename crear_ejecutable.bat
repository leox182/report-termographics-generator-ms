@echo off
echo ==========================================
echo   Generador de Reportes Termograficos
echo        Construccion de Ejecutable
echo ==========================================
echo.

REM Verificar si Python esta instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python no esta instalado o no esta en el PATH
    echo Por favor instala Python desde https://python.org
    pause
    exit /b 1
)

echo ✅ Python encontrado
echo.

REM Instalar dependencias
echo 📦 Instalando dependencias...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

if errorlevel 1 (
    echo ❌ Error instalando dependencias
    pause
    exit /b 1
)

echo ✅ Dependencias instaladas
echo.

REM Limpiar directorios anteriores
if exist "build" rmdir /s /q "build"
if exist "dist" rmdir /s /q "dist"
if exist "*.spec" del "*.spec"

echo 🔨 Construyendo ejecutable...

REM Construir el ejecutable
python -m PyInstaller ^
    --onefile ^
    --windowed ^
    --name=GeneradorReportesTermograficos ^
    --add-data="PORTADA..pdf;." ^
    --add-data="equipos.csv;." ^
    --add-data="gui;gui" ^
    --hidden-import=PIL._tkinter_finder ^
    --hidden-import=fitz ^
    --hidden-import=tkinter ^
    --hidden-import=tkinter.filedialog ^
    --hidden-import=tkinter.messagebox ^
    --hidden-import=tkinter.ttk ^
    gui_app.py

if errorlevel 1 (
    echo ❌ Error construyendo el ejecutable
    pause
    exit /b 1
)

echo.
echo ✅ Ejecutable construido exitosamente!
echo 📁 Ubicacion: dist\GeneradorReportesTermograficos.exe
echo.
echo 📋 Instrucciones:
echo 1. El ejecutable incluye todos los archivos necesarios
echo 2. Puedes distribuir solo el archivo .exe
echo 3. No requiere instalacion de Python en otras maquinas
echo.

pause
