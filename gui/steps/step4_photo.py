"""
Step 4: Test Photo Selection for Thermographic Report Generator
"""
import tkinter as tk
from tkinter import ttk
from gui.widgets.file_selector import FileSelector
from gui.widgets.image_preview import ImagePreview
from gui.utils.validators import validate_image_file, validate_text_field, ValidationError
from gui.utils.helpers import create_tooltip


class Step4Photo(tk.Frame):
    """
    Step 4: Test photo selection and description
    """
    
    def __init__(self, parent, on_change_callback=None):
        """
        Initialize Step 4
        
        Args:
            parent: Parent widget
            on_change_callback: Callback function when step data changes
        """
        super().__init__(parent, bg='white')
        
        self.on_change_callback = on_change_callback
        self.photo_path = ""
        self.photo_description = ""
        
        self.description_var = tk.StringVar()
        self.description_var.trace('w', self._on_description_change)
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the Step 4 UI"""
        # Configure grid
        self.columnconfigure(0, weight=1)
        
        # Main content frame
        content_frame = tk.Frame(self, bg='white')
        content_frame.grid(row=0, column=0, sticky='nsew', padx=40, pady=40)
        content_frame.columnconfigure(0, weight=1)
        content_frame.columnconfigure(1, weight=0)
        
        # Title
        title_label = tk.Label(
            content_frame,
            text="📸 Carga de foto durante la prueba",
            font=('Arial', 18, 'bold'),
            fg='#2c3e50',
            bg='white'
        )
        title_label.grid(row=0, column=0, columnspan=2, sticky='w', pady=(0, 15))
        
        # Description
        desc_text = (
            "Seleccione la fotografía tomada durante la ejecución de la prueba termográfica. "
            "Esta imagen aparecerá en la página 4 del reporte junto con el análisis de resultados. "
            "Opcionalmente, puede agregar una descripción de la imagen."
        )
        
        desc_label = tk.Label(
            content_frame,
            text=desc_text,
            font=('Arial', 11),
            fg='#7f8c8d',
            bg='white',
            wraplength=600,
            justify='left'
        )
        desc_label.grid(row=1, column=0, columnspan=2, sticky='w', pady=(0, 30))
        
        # File selection section (left side)
        file_section = self.create_file_section(content_frame)
        file_section.grid(row=2, column=0, sticky='nsew', pady=(0, 20), padx=(0, 20))
        
        # Preview section (right side)
        preview_section = self.create_preview_section(content_frame)
        preview_section.grid(row=2, column=1, sticky='nsew', pady=(0, 20))
        
        # Configure grid weights
        content_frame.rowconfigure(2, weight=1)
        content_frame.columnconfigure(0, weight=2)
        content_frame.columnconfigure(1, weight=1)
        
        # Description section
        desc_section = self.create_description_section(content_frame)
        desc_section.grid(row=3, column=0, columnspan=2, sticky='ew', pady=(0, 20))
        
        # Requirements section
        req_section = self.create_requirements_section(content_frame)
        req_section.grid(row=4, column=0, columnspan=2, sticky='ew')
        
    def create_file_section(self, parent):
        """Create the file selection section"""
        section_frame = tk.LabelFrame(
            parent,
            text="  Selección de Fotografía  ",
            font=('Arial', 12, 'bold'),
            fg='#34495e',
            bg='white',
            padx=20,
            pady=15
        )
        section_frame.columnconfigure(0, weight=1)
        
        # File selector
        self.file_selector = FileSelector(
            section_frame,
            file_types=[
                ("Imágenes", "*.jpg *.jpeg *.png *.bmp *.tiff *.tif"),
                ("JPEG", "*.jpg *.jpeg"),
                ("PNG", "*.png"),
                ("BMP", "*.bmp"),
                ("TIFF", "*.tiff *.tif"),
                ("Todos los archivos", "*.*")
            ],
            title="Seleccionar fotografía de la prueba",
            required=True,
            validation_func=validate_image_file,
            on_change=self._on_file_change
        )
        self.file_selector.grid(row=0, column=0, sticky='ew', pady=(10, 0))
        
        return section_frame
        
    def create_preview_section(self, parent):
        """Create the image preview section"""
        section_frame = tk.LabelFrame(
            parent,
            text="  Vista Previa  ",
            font=('Arial', 12, 'bold'),
            fg='#34495e',
            bg='white',
            padx=15,
            pady=15
        )
        
        # Image preview
        self.image_preview = ImagePreview(
            section_frame,
            max_width=250,
            max_height=200
        )
        self.image_preview.pack(padx=10, pady=10)
        
        return section_frame
        
    def create_description_section(self, parent):
        """Create the photo description section"""
        section_frame = tk.LabelFrame(
            parent,
            text="  Descripción de la Fotografía (Opcional)  ",
            font=('Arial', 12, 'bold'),
            fg='#34495e',
            bg='white',
            padx=20,
            pady=15
        )
        section_frame.columnconfigure(0, weight=1)
        
        # Description text area
        desc_frame = tk.Frame(section_frame, bg='white')
        desc_frame.grid(row=0, column=0, sticky='ew', pady=(10, 5))
        desc_frame.columnconfigure(0, weight=1)
        
        self.description_text = tk.Text(
            desc_frame,
            height=4,
            width=60,
            font=('Arial', 10),
            wrap='word',
            relief='solid',
            bd=1
        )
        self.description_text.grid(row=0, column=0, sticky='ew')
        
        # Scrollbar for text area
        desc_scrollbar = ttk.Scrollbar(
            desc_frame,
            orient='vertical',
            command=self.description_text.yview
        )
        desc_scrollbar.grid(row=0, column=1, sticky='ns')
        self.description_text.config(yscrollcommand=desc_scrollbar.set)
        
        # Bind text change event
        self.description_text.bind('<KeyRelease>', self._on_text_change)
        self.description_text.bind('<FocusOut>', self._on_text_change)
        
        # Character count
        self.char_count_label = tk.Label(
            section_frame,
            text="0 / 500 caracteres",
            font=('Arial', 9),
            fg='#7f8c8d',
            bg='white',
            anchor='e'
        )
        self.char_count_label.grid(row=1, column=0, sticky='e', pady=(5, 0))
        
        # Help text
        help_text = (
            "💡 Descripción opcional de la fotografía. Puede incluir detalles sobre las "
            "condiciones de la prueba, ubicación específica, o cualquier observación relevante."
        )
        
        help_label = tk.Label(
            section_frame,
            text=help_text,
            font=('Arial', 9),
            fg='#95a5a6',
            bg='white',
            wraplength=600,
            justify='left'
        )
        help_label.grid(row=2, column=0, sticky='w', pady=(10, 0))
        
        create_tooltip(
            self.description_text, 
            "Agregue una descripción opcional de la fotografía (máximo 500 caracteres)"
        )
        
        return section_frame
        
    def create_requirements_section(self, parent):
        """Create the requirements information section"""
        section_frame = tk.LabelFrame(
            parent,
            text="  Especificaciones de la Fotografía  ",
            font=('Arial', 12, 'bold'),
            fg='#34495e',
            bg='white',
            padx=20,
            pady=15
        )
        section_frame.columnconfigure(0, weight=1)
        section_frame.columnconfigure(1, weight=1)
        
        # Left column
        left_reqs = [
            "✅ Formatos: JPG, PNG, BMP, TIFF",
            "✅ Tamaño máximo: 10 MB",
            "✅ Resolución mínima: 800x600 px",
            "✅ Fotografía tomada durante la prueba"
        ]
        
        for i, req in enumerate(left_reqs):
            req_label = tk.Label(
                section_frame,
                text=req,
                font=('Arial', 10),
                fg='#27ae60',
                bg='white',
                anchor='w'
            )
            req_label.grid(row=i, column=0, sticky='w', pady=2, padx=10)
            
        # Right column
        right_reqs = [
            "✅ Imagen clara y enfocada",
            "✅ Buena iluminación",
            "✅ Equipo claramente visible",
            "✅ Sin obstrucciones importantes"
        ]
        
        for i, req in enumerate(right_reqs):
            req_label = tk.Label(
                section_frame,
                text=req,
                font=('Arial', 10),
                fg='#27ae60',
                bg='white',
                anchor='w'
            )
            req_label.grid(row=i, column=1, sticky='w', pady=2, padx=10)
            
        return section_frame
        
    def _on_file_change(self, file_path, is_valid):
        """Handle file selection change"""
        if is_valid and file_path:
            self.photo_path = file_path
            self.image_preview.set_image(file_path)
        else:
            self.photo_path = ""
            self.image_preview.clear_image()
            
        self._notify_change()
        
    def _on_text_change(self, event=None):
        """Handle description text change"""
        description = self.description_text.get('1.0', 'end-1c')
        char_count = len(description)
        
        # Update character count
        self.char_count_label.config(
            text=f"{char_count} / 500 caracteres",
            fg='#e74c3c' if char_count > 500 else '#7f8c8d'
        )
        
        # Validate and store description
        try:
            if description.strip():
                # Limit to 500 characters
                if char_count <= 500:
                    self.photo_description = validate_text_field(
                        description, 
                        "Descripción", 
                        min_length=0, 
                        max_length=500
                    )
                else:
                    self.photo_description = ""
            else:
                self.photo_description = ""
        except ValidationError:
            self.photo_description = ""
            
        self._notify_change()
        
    def _on_description_change(self, *args):
        """Handle description variable change"""
        # This method is kept for compatibility but actual handling is in _on_text_change
        pass
        
    def _notify_change(self):
        """Notify parent about data changes"""
        if self.on_change_callback:
            self.on_change_callback('photo_data', self.get_data(), self.is_valid())
            
    def get_data(self):
        """Get the step data"""
        return {
            'photo_path': self.photo_path,
            'photo_description': self.photo_description,
            'is_valid': self.is_valid()
        }
        
    def set_data(self, data):
        """Set the step data"""
        photo_path = data.get('photo_path', '')
        photo_description = data.get('photo_description', '')
        
        if photo_path:
            self.file_selector.set_file(photo_path)
            
        if photo_description:
            self.description_text.delete('1.0', 'end')
            self.description_text.insert('1.0', photo_description)
            
    def is_valid(self):
        """Check if the step is valid"""
        return bool(self.photo_path and self.file_selector.is_file_valid())
        
    def get_validation_message(self):
        """Get validation message if step is invalid"""
        if not self.photo_path:
            return "Por favor seleccione una fotografía de la prueba"
        if not self.file_selector.is_file_valid():
            return "La fotografía seleccionada no es válida"
        return ""
