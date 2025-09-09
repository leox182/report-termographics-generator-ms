# Generador de Reportes Termográficos - Interfaz Gráfica

## 🚀 Descripción

Aplicación de escritorio con interfaz gráfica para generar reportes termográficos de manera intuitiva y paso a paso.

## 📋 Requisitos Previos

- Python 3.7 o superior
- Dependencias:
  - `tkinter` (incluido en Python por defecto)
  - `Pillow` (para manejo de imágenes)
  - `PyMuPDF` (fitz) (para procesamiento de PDFs)

## 🔧 Instalación

```bash
pip install Pillow PyMuPDF
```

## 🏃‍♂️ Ejecución

```bash
python gui_app.py
```

## 📁 Archivos Requeridos

Asegúrese de tener los siguientes archivos en el directorio de la aplicación:

- `PORTADA..pdf` - Plantilla base del reporte
- `equipos.csv` - Base de datos de equipos

## 🎯 Uso de la Aplicación

### Paso 1: Carga del Reporte PDF

1. Haga clic en "📂 Examinar"
2. Seleccione el archivo PDF con los datos termográficos originales
3. El sistema validará que el archivo sea legible y contenga datos válidos

### Paso 2: Información del Proyecto

1. **Company**: Ingrese el nombre de la empresa
2. **Site**: Ingrese el nombre del sitio o ubicación
3. **Equipment**: Busque y seleccione el equipo de la lista
   - Use el campo de búsqueda para filtrar equipos
   - Los datos del equipo (tipo, carga, tiempo de prueba) se cargarán automáticamente

### Paso 3: Diagrama Unifilar

1. Seleccione la imagen del diagrama unifilar del equipo
2. **Opcional**: Active "🚫 Omitir diagrama unifilar" si no está disponible
3. Formatos soportados: JPG, PNG, BMP, TIFF
4. Tamaño máximo: 10 MB
5. La vista previa mostrará la imagen seleccionada

### Paso 4: Foto de Prueba

1. Seleccione la fotografía tomada durante la prueba termográfica
2. **Opcional**: Agregue una descripción de la imagen (máximo 500 caracteres)
3. Esta imagen aparecerá en el reporte junto con el análisis

### Generación del Reporte

1. Una vez completados todos los pasos, haga clic en "🔥 Generar Reporte"
2. El sistema procesará los datos y generará el PDF final
3. Se mostrará una confirmación con la ubicación del archivo generado
4. Opción para abrir el reporte automáticamente

## 📂 Archivos Generados

- `reporte_termografico_[NOMBRE_EQUIPO].pdf` - Reporte final generado

## ✨ Características

- ✅ Validaciones en tiempo real
- 🔍 Vistas previas de imágenes
- 📊 Barra de progreso visual
- 💬 Textos de ayuda contextuales
- ⚠️ Manejo robusto de errores
- 🎯 Navegación intuitiva paso a paso
- 🔄 Generación en segundo plano con indicador de progreso

## 🐛 Solución de Problemas

### Error: "No se encontró PORTADA..pdf"

- Asegúrese de que el archivo `PORTADA..pdf` esté en el directorio de la aplicación

### Error: "No se pudieron cargar los datos de equipos"

- Verifique que el archivo `equipos.csv` existe y tiene el formato correcto
- Revise que el archivo no esté abierto en otra aplicación

### Error: "El PDF no contiene páginas"

- Verifique que el archivo PDF seleccionado no esté corrupto
- Intente con otro archivo PDF

### Error: "La imagen es muy grande"

- Reduzca el tamaño del archivo de imagen (máximo 10 MB)
- Use un formato comprimido como JPG

## 📧 Soporte

En caso de problemas, verifique:

1. Que todos los archivos requeridos estén presentes
2. Que las dependencias estén instaladas correctamente
3. Que los archivos de entrada sean válidos y accesibles

---

**Desarrollado para el procesamiento eficiente de reportes termográficos** 🔥📊
