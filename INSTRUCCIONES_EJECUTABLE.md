# 📋 Instrucciones para crear el Ejecutable

## 🎯 Objetivo

Crear un ejecutable standalone (.exe) del Generador de Reportes Termográficos que pueda ser distribuido a tus compañeros sin necesidad de que tengan Python instalado.

## 📋 Requisitos Previos

- Python 3.7 o superior instalado
- Conexión a internet para descargar dependencias

## 🚀 Métodos para crear el ejecutable

### Método 1: Script PowerShell (Recomendado)

```powershell
# Ejecuta en PowerShell:
.\crear_ejecutable.ps1
```

### Método 2: Script Batch

```cmd
# Ejecuta en Command Prompt:
crear_ejecutable.bat
```

### Método 3: Manualmente

```cmd
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Crear el ejecutable
python -m PyInstaller --onefile --windowed --name=GeneradorReportesTermograficos --add-data="PORTADA..pdf;." --add-data="equipos.csv;." --add-data="gui;gui" --hidden-import=PIL._tkinter_finder --hidden-import=fitz --hidden-import=tkinter gui_app.py
```

## 📁 Resultado

- El ejecutable se generará en: `dist/GeneradorReportesTermograficos.exe`
- Tamaño aproximado: 80-120 MB (incluye todo lo necesario)

## 📦 Distribución

1. **Solo necesitas distribuir**: `GeneradorReportesTermograficos.exe`
2. **No requiere instalación**: Simplemente ejecutar el .exe
3. **Completamente independiente**: No necesita Python ni bibliotecas adicionales

## 🔧 Solución de Problemas

### Error: "Python no encontrado"

- Instala Python desde https://python.org
- Asegúrate de marcar "Add Python to PATH" durante la instalación

### Error: "Módulo no encontrado"

```cmd
pip install --upgrade pip
pip install -r requirements.txt
```

### Error: "Archivo no encontrado"

Verifica que estos archivos estén presentes:

- `gui_app.py`
- `PORTADA..pdf`
- `equipos.csv`
- Carpeta `gui/` completa

### El ejecutable es muy grande

- Es normal, incluye Python completo y todas las dependencias
- Para reducir tamaño, puedes usar `--exclude-module` para módulos no necesarios

## 📋 Archivos Incluidos en el Ejecutable

- ✅ Aplicación GUI completa
- ✅ Archivo de portada PDF
- ✅ Base de datos de equipos (CSV)
- ✅ Todas las bibliotecas Python necesarias
- ✅ Interfaz gráfica (Tkinter)

## 🎯 Uso del Ejecutable

Tus compañeros solo necesitan:

1. Descargar `GeneradorReportesTermograficos.exe`
2. Hacer doble clic para ejecutar
3. Usar la aplicación normalmente

## 📞 Soporte

Si hay problemas durante la creación del ejecutable:

1. Verifica que todos los archivos estén presentes
2. Ejecuta los scripts como administrador si es necesario
3. Revisa que Python esté correctamente instalado
