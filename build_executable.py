"""
Script para construir el ejecutable del generador de reportes termográficos
"""
import os
import sys
import subprocess
import shutil

def install_dependencies():
    """Instala las dependencias necesarias"""
    print("📦 Instalando dependencias...")
    
    dependencies = [
        'PyMuPDF',
        'Pillow',
        'pyinstaller'
    ]
    
    for dep in dependencies:
        try:
            print(f"Instalando {dep}...")
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', dep])
        except subprocess.CalledProcessError as e:
            print(f"❌ Error instalando {dep}: {e}")
            return False
    
    return True

def create_spec_file():
    """Crea el archivo .spec para PyInstaller"""
    spec_content = '''# -*- mode: python ; coding: utf-8 -*-

import os

block_cipher = None

# Get the current directory
current_dir = os.path.dirname(os.path.abspath('__file__'))

a = Analysis(
    ['gui_app.py'],
    pathex=[current_dir],
    binaries=[],
    datas=[
        ('PORTADA..pdf', '.'),
        ('equipos.csv', '.'),
        ('gui', 'gui'),
    ],
    hiddenimports=[
        'PIL._tkinter_finder',
        'fitz',
        'PIL',
        'tkinter',
        'tkinter.filedialog',
        'tkinter.messagebox',
        'tkinter.ttk',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='GeneradorReportesTermograficos',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,
)
'''
    
    with open('generador_reportes.spec', 'w', encoding='utf-8') as f:
        f.write(spec_content)
    
    print("📄 Archivo .spec creado correctamente")

def build_executable():
    """Construye el ejecutable usando PyInstaller"""
    print("🔨 Construyendo ejecutable...")
    
    try:
        # Limpiar directorios anteriores
        if os.path.exists('build'):
            shutil.rmtree('build')
        if os.path.exists('dist'):
            shutil.rmtree('dist')
            
        # Ejecutar PyInstaller
        subprocess.check_call([
            sys.executable, '-m', 'PyInstaller',
            '--onefile',
            '--windowed',
            '--name=GeneradorReportesTermograficos',
            '--add-data=PORTADA..pdf;.',
            '--add-data=equipos.csv;.',
            '--add-data=gui;gui',
            '--hidden-import=PIL._tkinter_finder',
            '--hidden-import=fitz',
            '--hidden-import=tkinter',
            '--hidden-import=tkinter.filedialog',
            '--hidden-import=tkinter.messagebox',
            '--hidden-import=tkinter.ttk',
            'gui_app.py'
        ])
        
        print("✅ Ejecutable construido exitosamente!")
        print("📁 El ejecutable se encuentra en: dist/GeneradorReportesTermograficos.exe")
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Error construyendo el ejecutable: {e}")
        return False

def create_installer_script():
    """Crea un script de instalación simple"""
    installer_content = '''@echo off
echo ==========================================
echo   Generador de Reportes Termograficos
echo ==========================================
echo.
echo Instalando dependencias...
pip install PyMuPDF Pillow pyinstaller

echo.
echo Construyendo ejecutable...
python build_executable.py

echo.
echo Proceso completado!
pause
'''
    
    with open('install.bat', 'w', encoding='utf-8') as f:
        f.write(installer_content)
    
    print("📄 Script de instalación creado: install.bat")

def main():
    """Función principal"""
    print("🚀 Iniciando construcción del ejecutable...")
    print("=" * 50)
    
    # Verificar archivos requeridos
    required_files = ['gui_app.py', 'PORTADA..pdf', 'equipos.csv']
    missing_files = []
    
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("❌ Archivos faltantes:")
        for file in missing_files:
            print(f"   - {file}")
        return
    
    # Instalar dependencias
    if not install_dependencies():
        print("❌ Error instalando dependencias")
        return
    
    # Crear archivo .spec
    create_spec_file()
    
    # Construir ejecutable
    if build_executable():
        print("\n🎉 ¡Ejecutable creado exitosamente!")
        print("📂 Ubicación: dist/GeneradorReportesTermograficos.exe")
        print("\n📋 Instrucciones:")
        print("1. El ejecutable incluye todos los archivos necesarios")
        print("2. Puedes distribuir solo el archivo .exe")
        print("3. No requiere instalación de Python en otras máquinas")
    else:
        print("❌ Error en la construcción del ejecutable")
    
    # Crear script de instalación
    create_installer_script()

if __name__ == "__main__":
    main()
