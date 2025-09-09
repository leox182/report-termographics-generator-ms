# Plan para Implementar Interfaz Gráfica Local

## Generador de Reportes Termográficos

### 📋 Resumen del Proyecto Actual

El proyecto es un generador de reportes termográficos que actualmente funciona por línea de comandos. Toma:

- Un PDF de termografía original
- Datos de equipos desde un CSV
- Imágenes para diferentes secciones del reporte
- Información de la empresa y sitio

Y genera un reporte PDF completo con análisis de temperaturas y conclusiones.

### 🎯 Objetivo

Crear una interfaz gráfica de usuario (GUI) local que guíe al usuario paso a paso a través del proceso de generación de reportes, con validaciones, textos de ayuda y una experiencia intuitiva.

### 🛠️ Tecnología Propuesta

**Tkinter** - Razones:

- Incluido por defecto en Python
- No requiere instalaciones adicionales
- Perfecto para aplicaciones de escritorio simples
- Soporte nativo para widgets de archivos
- Fácil de implementar validaciones en tiempo real

### 📐 Diseño de la Interfaz

#### 🎨 Estructura General

```
┌─────────────────────────────────────────────────────────┐
│  Generador de Reportes Termográficos - Paso X de 4     │
├─────────────────────────────────────────────────────────┤
│  [Barra de Progreso]                                    │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  [Contenido específico del paso actual]                │
│                                                         │
├─────────────────────────────────────────────────────────┤
│  [Anterior]                    [Siguiente] [Generar]    │
└─────────────────────────────────────────────────────────┘
```

#### 📝 Pasos de la Interfaz

##### **Paso 1: Carga del Reporte Termográfico Original**

- **Título**: "Seleccione el reporte de termografía original"
- **Elementos**:
  - Campo de archivo con botón "Examinar"
  - Validación: Solo archivos `.pdf`
  - Vista previa: Mostrar nombre del archivo seleccionado
  - Texto de ayuda: "Seleccione el archivo PDF que contiene los datos termográficos originales obtenidos durante la prueba"
- **Validaciones**:
  - Archivo debe existir
  - Debe ser formato PDF
  - El archivo debe ser legible por PyMuPDF

##### **Paso 2: Información del Proyecto**

- **Título**: "Información del proyecto y equipo"
- **Elementos**:
  - Campo texto: "Company" (obligatorio)
  - Campo texto: "Site" (obligatorio)
  - Dropdown: "Equipment Name" (carga desde equipos.csv)
  - Campo de búsqueda para filtrar equipos
  - Información automática del equipo seleccionado:
    - Tipo de equipo (solo lectura)
    - Carga (solo lectura)
    - Tiempo de prueba (solo lectura)
- **Validaciones**:
  - Todos los campos obligatorios completados
  - Equipo debe existir en la base de datos CSV
- **Texto de ayuda**: "Ingrese la información de la empresa, sitio y seleccione el equipo desde la lista precargada"

##### **Paso 3: Diagrama Unifilar**

- **Título**: "Carga del diagrama unifilar"
- **Elementos**:
  - Campo de archivo con botón "Examinar"
  - Vista previa de imagen (thumbnail pequeño)
  - Validación: Solo imágenes (jpg, jpeg, png, bmp)
  - Checkbox: "Omitir diagrama unifilar" (opcional)
- **Validaciones**:
  - Si no se omite, el archivo debe ser una imagen válida
  - Tamaño de archivo razonable (< 10MB)
- **Texto de ayuda**: "Seleccione la imagen del diagrama unifilar del equipo. Esta imagen aparecerá en la página 3 del reporte"

##### **Paso 4: Foto de Prueba**

- **Título**: "Carga de foto durante la prueba"
- **Elementos**:
  - Campo de archivo con botón "Examinar"
  - Vista previa de imagen (thumbnail pequeño)
  - Validación: Solo imágenes (jpg, jpeg, png, bmp)
  - Campo opcional de descripción de la imagen
- **Validaciones**:
  - Archivo debe ser una imagen válida
  - Tamaño de archivo razonable (< 10MB)
- **Texto de ayuda**: "Seleccione la fotografía tomada durante la ejecución de la prueba termográfica. Esta imagen aparecerá en la página 4 del reporte junto con el análisis"

#### 🔧 Características Adicionales de la Interfaz

##### **Barra de Progreso**

- Indicador visual del paso actual (1/4, 2/4, etc.)
- Barra de progreso gráfica

##### **Navegación**

- Botón "Anterior": Permite regresar al paso anterior
- Botón "Siguiente": Avanza al siguiente paso (solo si validaciones pasan)
- Botón "Generar Reporte": Solo disponible en el paso 4 con todo validado

##### **Validaciones en Tiempo Real**

- Indicadores visuales (✅ ❌) junto a cada campo
- Mensajes de error claros y específicos
- Campos requeridos marcados con asterisco (\*)

##### **Experiencia de Usuario**

- Tooltips explicativos al pasar el mouse
- Atajos de teclado (Enter para continuar, Esc para cancelar)
- Confirmación antes de generar el reporte
- Barra de progreso durante la generación

### 🗂️ Estructura de Archivos Propuesta

```
project/
├── main.py                    # Código actual (renombrar a core_logic.py)
├── gui_app.py                 # Nueva aplicación GUI principal
├── gui/
│   ├── __init__.py
│   ├── main_window.py         # Ventana principal
│   ├── steps/
│   │   ├── __init__.py
│   │   ├── step1_pdf.py       # Paso 1: Carga PDF
│   │   ├── step2_project.py   # Paso 2: Info proyecto
│   │   ├── step3_diagram.py   # Paso 3: Diagrama unifilar
│   │   └── step4_photo.py     # Paso 4: Foto prueba
│   ├── widgets/
│   │   ├── __init__.py
│   │   ├── file_selector.py   # Widget selector de archivos
│   │   ├── progress_bar.py    # Widget barra de progreso
│   │   └── image_preview.py   # Widget vista previa imágenes
│   └── utils/
│       ├── __init__.py
│       ├── validators.py      # Funciones de validación
│       └── helpers.py         # Funciones auxiliares GUI
├── core_logic.py              # Lógica actual renombrada
├── equipos.csv               # Archivo existente
└── PORTADA..pdf              # Archivo existente
```

### 🔄 Flujo de la Aplicación

1. **Inicio**: Mostrar ventana principal con Paso 1
2. **Navegación**: Usuario completa cada paso secuencialmente
3. **Validación**: En cada paso, validar datos antes de permitir avance
4. **Recolección**: Almacenar todos los datos ingresados
5. **Generación**: Llamar a la lógica original con los datos recolectados
6. **Resultado**: Mostrar diálogo de éxito/error con ubicación del archivo

### 📋 Requisitos Técnicos

#### **Dependencias Adicionales**

- `tkinter` (incluido en Python por defecto)
- `Pillow` (para manejo de imágenes en GUI) - `pip install Pillow`

#### **Validaciones Requeridas**

- Existencia de archivos
- Formatos de archivos válidos
- Tamaños de archivos apropiados
- Campos obligatorios completados
- Equipo existe en CSV

#### **Manejo de Errores**

- Try-catch en todas las operaciones de archivos
- Mensajes de error usuario-amigables
- Logging para debugging
- Rollback en caso de errores durante generación

### 🎨 Consideraciones de Diseño

#### **Responsive**

- Ventana redimensionable con tamaño mínimo
- Layout que se adapta al tamaño de ventana

#### **Accesibilidad**

- Orden de tabulación lógico
- Atajos de teclado
- Contraste adecuado
