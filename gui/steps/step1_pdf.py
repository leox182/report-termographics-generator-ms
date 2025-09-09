"""
Step 1: PDF File Selection for Thermographic Report Generator
"""
import tkinter as tk
from tkinter import ttk
from gui.widgets.file_selector import FileSelector
from gui.utils.validators import validate_pdf_file
from gui.utils.helpers import create_tooltip


class Step1PDF(tk.Frame):
    """
    Step 1: PDF file selection and validation
    """
    
    def __init__(self, parent, on_change_callback=None):
        """
        Initialize Step 1
        
        Args:
            parent: Parent widget
            on_change_callback: Callback function when step data changes
        """
        super().__init__(parent, bg='white')
        
        self.on_change_callback = on_change_callback
        self.pdf_path = ""
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the Step 1 UI"""
        # Configure grid
        self.columnconfigure(0, weight=1)
        
        # Main content frame
        content_frame = tk.Frame(self, bg='white')
        content_frame.grid(row=0, column=0, sticky='nsew', padx=40, pady=40)
        content_frame.columnconfigure(0, weight=1)
        
        # Title
        title_label = tk.Label(
            content_frame,
            text="📄 Seleccione el reporte de termografía original",
            font=('Arial', 18, 'bold'),
            fg='#2c3e50',
            bg='white'
        )
        title_label.grid(row=0, column=0, sticky='w', pady=(0, 15))
        
        # Description
        desc_text = (
            "Seleccione el archivo PDF que contiene los datos termográficos originales "
            "obtenidos durante la prueba. Este archivo debe contener al menos 3 páginas "
            "con las mediciones de temperatura correspondientes a los diferentes intervalos de tiempo."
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
        desc_label.grid(row=1, column=0, sticky='w', pady=(0, 30))
        
        # File selection section
        file_section = self.create_file_section(content_frame)
        file_section.grid(row=2, column=0, sticky='ew', pady=(0, 30))
        
        # Requirements section
        req_section = self.create_requirements_section(content_frame)
        req_section.grid(row=3, column=0, sticky='ew')
        
    def create_file_section(self, parent):
        """Create the file selection section"""
        section_frame = tk.LabelFrame(
            parent,
            text="  Archivo PDF  ",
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
            file_types=[("Archivos PDF", "*.pdf"), ("Todos los archivos", "*.*")],
            title="Seleccionar reporte termográfico PDF",
            required=True,
            validation_func=validate_pdf_file,
            on_change=self._on_file_change
        )
        self.file_selector.grid(row=0, column=0, sticky='ew', pady=(10, 0))
        
        return section_frame
        
    def create_requirements_section(self, parent):
        """Create the requirements information section"""
        section_frame = tk.LabelFrame(
            parent,
            text="  Requisitos del archivo  ",
            font=('Arial', 12, 'bold'),
            fg='#34495e',
            bg='white',
            padx=20,
            pady=15
        )
        
        requirements = [
            "✓ Archivo en formato PDF",
            "✓ Contiene datos de mediciones termográficas",
            "✓ Al menos 3 páginas con registros de temperatura",
            "✓ Archivo legible y no corrupto",
            "✓ Contiene patrones de temperatura reconocibles (Sp1, Sp2, etc.)"
        ]
        
        for i, req in enumerate(requirements):
            req_label = tk.Label(
                section_frame,
                text=req,
                font=('Arial', 10),
                fg='#27ae60' if req.startswith('✓') else '#7f8c8d',
                bg='white',
                anchor='w'
            )
            req_label.grid(row=i, column=0, sticky='w', pady=3, padx=10)
            
        return section_frame
        
    def _on_file_change(self, file_path, is_valid):
        """Handle file selection change"""
        self.pdf_path = file_path if is_valid else ""
        
        # Call change callback
        if self.on_change_callback:
            self.on_change_callback('pdf_path', self.pdf_path, is_valid)
            
    def get_data(self):
        """Get the step data"""
        return {
            'pdf_path': self.pdf_path,
            'is_valid': self.is_valid()
        }
        
    def set_data(self, data):
        """Set the step data"""
        pdf_path = data.get('pdf_path', '')
        if pdf_path:
            self.file_selector.set_file(pdf_path)
            
    def is_valid(self):
        """Check if the step is valid"""
        return bool(self.pdf_path and self.file_selector.is_file_valid())
        
    def get_validation_message(self):
        """Get validation message if step is invalid"""
        if not self.pdf_path:
            return "Por favor seleccione un archivo PDF"
        if not self.file_selector.is_file_valid():
            return "El archivo PDF seleccionado no es válido"
        return ""
