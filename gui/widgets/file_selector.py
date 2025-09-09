"""
File Selector Widget for the Thermographic Report Generator GUI
"""
import tkinter as tk
from tkinter import ttk
import os
from gui.utils.helpers import create_file_selector, get_file_info, create_tooltip
from gui.utils.validators import ValidationError


class FileSelector(tk.Frame):
    """
    A custom file selector widget with validation and preview
    """
    
    def __init__(self, parent, file_types, title="Seleccionar archivo", 
                 required=True, validation_func=None, on_change=None):
        """
        Initialize the file selector
        
        Args:
            parent: Parent widget
            file_types: List of tuples (description, extension)
            title: Dialog title
            required: Whether file selection is required
            validation_func: Function to validate selected file
            on_change: Callback function when file changes
        """
        super().__init__(parent)
        
        self.file_types = file_types
        self.title = title
        self.required = required
        self.validation_func = validation_func
        self.on_change = on_change
        
        self.selected_file = ""
        self.is_valid = False
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the file selector UI"""
        # Configure grid
        self.columnconfigure(1, weight=1)
        
        # File path entry
        self.path_var = tk.StringVar()
        self.path_var.trace('w', self._on_path_change)
        
        self.path_entry = tk.Entry(
            self,
            textvariable=self.path_var,
            font=('Arial', 10),
            state='readonly',
            bg='white'
        )
        self.path_entry.grid(row=0, column=0, columnspan=2, sticky='ew', padx=(0, 10))
        
        # Browse button
        self.browse_button = tk.Button(
            self,
            text="📂 Examinar",
            command=self._browse_file,
            font=('Arial', 9),
            padx=15,
            pady=5
        )
        self.browse_button.grid(row=0, column=2, padx=(5, 0))
        
        # Status frame
        self.status_frame = tk.Frame(self)
        self.status_frame.grid(row=1, column=0, columnspan=3, sticky='ew', pady=(5, 0))
        self.status_frame.columnconfigure(1, weight=1)
        
        # Status icon
        self.status_icon = tk.Label(
            self.status_frame,
            text="⚪",
            font=('Arial', 12)
        )
        self.status_icon.grid(row=0, column=0, padx=(0, 5))
        
        # Status message
        self.status_label = tk.Label(
            self.status_frame,
            text="No hay archivo seleccionado" if self.required else "Archivo opcional",
            font=('Arial', 9),
            fg='#7f8c8d',
            anchor='w'
        )
        self.status_label.grid(row=0, column=1, sticky='ew')
        
        # File info
        self.info_label = tk.Label(
            self.status_frame,
            text="",
            font=('Arial', 8),
            fg='#95a5a6',
            anchor='e'
        )
        self.info_label.grid(row=0, column=2, padx=(5, 0))
        
        # Add tooltips
        create_tooltip(self.browse_button, f"Hacer clic para {self.title.lower()}")
        
    def _browse_file(self):
        """Open file browser dialog"""
        file_path = create_file_selector(
            self,
            self.file_types,
            initial_dir=os.path.dirname(self.selected_file) if self.selected_file else None
        )
        
        if file_path:
            self.set_file(file_path)
            
    def _on_path_change(self, *args):
        """Handle path variable change"""
        # This is called when path_var changes
        pass
        
    def set_file(self, file_path):
        """Set the selected file and validate it"""
        self.selected_file = file_path
        self.path_var.set(file_path)
        
        # Validate file
        self._validate_file()
        
        # Update UI
        self._update_ui()
        
        # Call change callback
        if self.on_change:
            self.on_change(file_path, self.is_valid)
            
    def _validate_file(self):
        """Validate the selected file"""
        self.is_valid = False
        
        if not self.selected_file:
            if self.required:
                self.status_message = "Archivo requerido"
                self.status_color = '#e74c3c'
                self.status_icon_text = "❌"
            else:
                self.status_message = "Archivo opcional"
                self.status_color = '#7f8c8d'
                self.status_icon_text = "⚪"
                self.is_valid = True  # Optional files are valid when empty
            return
            
        # Check if file exists
        if not os.path.exists(self.selected_file):
            self.status_message = "El archivo no existe"
            self.status_color = '#e74c3c'
            self.status_icon_text = "❌"
            return
            
        # Run custom validation if provided
        if self.validation_func:
            try:
                self.validation_func(self.selected_file)
                self.is_valid = True
                self.status_message = "Archivo válido"
                self.status_color = '#27ae60'
                self.status_icon_text = "✅"
            except ValidationError as e:
                self.status_message = str(e)
                self.status_color = '#e74c3c'
                self.status_icon_text = "❌"
            except Exception as e:
                self.status_message = f"Error de validación: {str(e)}"
                self.status_color = '#e74c3c'
                self.status_icon_text = "❌"
        else:
            # No custom validation, just check existence
            self.is_valid = True
            self.status_message = "Archivo seleccionado"
            self.status_color = '#27ae60'
            self.status_icon_text = "✅"
            
    def _update_ui(self):
        """Update the UI based on validation results"""
        # Update status
        self.status_label.config(text=self.status_message, fg=self.status_color)
        self.status_icon.config(text=self.status_icon_text)
        
        # Update file info
        if self.selected_file and os.path.exists(self.selected_file):
            file_info = get_file_info(self.selected_file)
            if file_info:
                self.info_label.config(text=file_info['size_formatted'])
            else:
                self.info_label.config(text="")
        else:
            self.info_label.config(text="")
            
    def get_file(self):
        """Get the selected file path"""
        return self.selected_file
        
    def is_file_valid(self):
        """Check if the selected file is valid"""
        return self.is_valid
        
    def clear(self):
        """Clear the selected file"""
        self.set_file("")
        
    def set_required(self, required):
        """Set whether file selection is required"""
        self.required = required
        self._validate_file()
        self._update_ui()
