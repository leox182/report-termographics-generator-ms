"""
Step 3: Diagram Selection for Thermographic Report Generator
"""
import tkinter as tk
from tkinter import ttk
from gui.widgets.file_selector import FileSelector
from gui.widgets.image_preview import ImagePreview
from gui.utils.validators import validate_image_file
from gui.utils.helpers import create_tooltip


class Step3Diagram(tk.Frame):
    """
    Step 3: Unifilar diagram image selection
    """
    
    def __init__(self, parent, on_change_callback=None):
        """
        Initialize Step 3
        
        Args:
            parent: Parent widget
            on_change_callback: Callback function when step data changes
        """
        super().__init__(parent, bg='white')
        
        self.on_change_callback = on_change_callback
        self.diagram_path = ""
        self.skip_diagram = False
        
        self.skip_var = tk.BooleanVar()
        self.skip_var.trace('w', self._on_skip_change)
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the Step 3 UI"""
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
            text="📋 Carga del diagrama unifilar",
            font=('Arial', 18, 'bold'),
            fg='#2c3e50',
            bg='white'
        )
        title_label.grid(row=0, column=0, columnspan=2, sticky='w', pady=(0, 15))
        
        # Description
        desc_text = (
            "Seleccione la imagen del diagrama unifilar del equipo. Esta imagen aparecerá "
            "en la página 3 del reporte. El diagrama unifilar es opcional y puede omitirse "
            "si no está disponible."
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
        
        # Skip option
        skip_frame = tk.Frame(content_frame, bg='white')
        skip_frame.grid(row=2, column=0, columnspan=2, sticky='ew', pady=(0, 20))
        
        self.skip_checkbox = tk.Checkbutton(
            skip_frame,
            text="🚫 Omitir diagrama unifilar (opcional)",
            variable=self.skip_var,
            font=('Arial', 11),
            fg='#34495e',
            bg='white',
            activebackground='white',
            activeforeground='#2c3e50'
        )
        self.skip_checkbox.pack(anchor='w')
        
        create_tooltip(
            self.skip_checkbox, 
            "Active esta opción si no tiene disponible el diagrama unifilar"
        )
        
        # File selection section (left side)
        file_section = self.create_file_section(content_frame)
        file_section.grid(row=3, column=0, sticky='nsew', pady=(0, 20), padx=(0, 20))
        
        # Preview section (right side)
        preview_section = self.create_preview_section(content_frame)
        preview_section.grid(row=3, column=1, sticky='nsew', pady=(0, 20))
        
        # Configure grid weights
        content_frame.rowconfigure(3, weight=1)
        content_frame.columnconfigure(0, weight=2)
        content_frame.columnconfigure(1, weight=1)
        
        # Requirements section
        req_section = self.create_requirements_section(content_frame)
        req_section.grid(row=4, column=0, columnspan=2, sticky='ew')
        
    def create_file_section(self, parent):
        """Create the file selection section"""
        section_frame = tk.LabelFrame(
            parent,
            text="  Selección de Imagen  ",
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
            title="Seleccionar imagen del diagrama unifilar",
            required=False,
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
        
    def create_requirements_section(self, parent):
        """Create the requirements information section"""
        section_frame = tk.LabelFrame(
            parent,
            text="  Especificaciones de la Imagen  ",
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
            "✓ Formatos: JPG, PNG, BMP, TIFF",
            "✓ Tamaño máximo: 10 MB",
            "✓ Resolución recomendada: 300 DPI o superior"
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
            "✓ Imagen clara y legible",
            "✓ Diagrama completo del equipo",
            "✓ Buena calidad sin distorsiones"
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
        
    def _on_skip_change(self, *args):
        """Handle skip checkbox change"""
        self.skip_diagram = self.skip_var.get()
        
        # Enable/disable file selection based on skip option
        if self.skip_diagram:
            # Disable file selection
            for child in self.file_selector.winfo_children():
                if isinstance(child, tk.Button):
                    child.config(state='disabled')
                elif isinstance(child, tk.Entry):
                    child.config(state='disabled')
            
            # Clear current selection
            self.file_selector.clear()
            self.image_preview.clear_image()
            self.diagram_path = ""
            
        else:
            # Enable file selection
            for child in self.file_selector.winfo_children():
                if isinstance(child, tk.Button):
                    child.config(state='normal')
                elif isinstance(child, tk.Entry):
                    child.config(state='readonly')
                    
        self._notify_change()
        
    def _on_file_change(self, file_path, is_valid):
        """Handle file selection change"""
        if is_valid and file_path:
            self.diagram_path = file_path
            self.image_preview.set_image(file_path)
        else:
            self.diagram_path = ""
            self.image_preview.clear_image()
            
        self._notify_change()
        
    def _notify_change(self):
        """Notify parent about data changes"""
        if self.on_change_callback:
            self.on_change_callback('diagram_data', self.get_data(), self.is_valid())
            
    def get_data(self):
        """Get the step data"""
        return {
            'diagram_path': self.diagram_path,
            'skip_diagram': self.skip_diagram,
            'is_valid': self.is_valid()
        }
        
    def set_data(self, data):
        """Set the step data"""
        diagram_path = data.get('diagram_path', '')
        skip_diagram = data.get('skip_diagram', False)
        
        self.skip_var.set(skip_diagram)
        
        if diagram_path and not skip_diagram:
            self.file_selector.set_file(diagram_path)
            
    def is_valid(self):
        """Check if the step is valid"""
        # Step is valid if diagram is skipped OR a valid diagram is selected
        if self.skip_diagram:
            return True
        
        return bool(self.diagram_path and self.file_selector.is_file_valid())
        
    def get_validation_message(self):
        """Get validation message if step is invalid"""
        if not self.skip_diagram and not self.diagram_path:
            return "Por favor seleccione una imagen del diagrama unifilar o active la opción para omitir"
        if not self.skip_diagram and not self.file_selector.is_file_valid():
            return "La imagen del diagrama seleccionada no es válida"
        return ""
