"""
Step 2: Project Information and Equipment Selection
"""
import tkinter as tk
from tkinter import ttk, messagebox
from gui.utils.validators import validate_text_field, load_equipment_data, ValidationError
from gui.utils.helpers import create_tooltip, show_error_message
import threading


class Step2Project(tk.Frame):
    """
    Step 2: Project information and equipment selection
    """
    
    def __init__(self, parent, on_change_callback=None):
        """
        Initialize Step 2
        
        Args:
            parent: Parent widget
            on_change_callback: Callback function when step data changes
        """
        super().__init__(parent, bg='white')
        
        self.on_change_callback = on_change_callback
        
        # Data
        self.company = ""
        self.site = ""
        self.equipment_name = ""
        self.equipment_data = {}
        self.all_equipment_data = {}
        
        # UI variables
        self.company_var = tk.StringVar()
        self.site_var = tk.StringVar()
        self.equipment_var = tk.StringVar()
        self.search_var = tk.StringVar()
        
        # Bind change events
        self.company_var.trace('w', self._on_company_change)
        self.site_var.trace('w', self._on_site_change)
        self.equipment_var.trace('w', self._on_equipment_change)
        self.search_var.trace('w', self._on_search_change)
        
        self.setup_ui()
        self.load_equipment_data()
        
    def setup_ui(self):
        """Setup the Step 2 UI"""
        # Configure grid
        self.columnconfigure(0, weight=1)
        
        # Main content frame
        content_frame = tk.Frame(self, bg='white')
        content_frame.grid(row=0, column=0, sticky='nsew', padx=40, pady=40)
        content_frame.columnconfigure(0, weight=1)
        
        # Title
        title_label = tk.Label(
            content_frame,
            text="🏢 Información del proyecto y equipo",
            font=('Arial', 18, 'bold'),
            fg='#2c3e50',
            bg='white'
        )
        title_label.grid(row=0, column=0, sticky='w', pady=(0, 15))
        
        # Description
        desc_text = (
            "Ingrese la información de la empresa, sitio y seleccione el equipo desde "
            "la lista precargada. Los datos del equipo se cargarán automáticamente."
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
        
        # Project info section
        project_section = self.create_project_section(content_frame)
        project_section.grid(row=2, column=0, sticky='ew', pady=(0, 20))
        
        # Equipment selection section
        equipment_section = self.create_equipment_section(content_frame)
        equipment_section.grid(row=3, column=0, sticky='ew', pady=(0, 20))
        
        # Equipment details section
        details_section = self.create_details_section(content_frame)
        details_section.grid(row=4, column=0, sticky='ew')
        
    def create_project_section(self, parent):
        """Create the project information section"""
        section_frame = tk.LabelFrame(
            parent,
            text="  Información del Proyecto  ",
            font=('Arial', 12, 'bold'),
            fg='#34495e',
            bg='white',
            padx=20,
            pady=15
        )
        section_frame.columnconfigure(1, weight=1)
        
        # Company field
        tk.Label(
            section_frame,
            text="Company: *",
            font=('Arial', 11, 'bold'),
            fg='#2c3e50',
            bg='white'
        ).grid(row=0, column=0, sticky='w', pady=(10, 5), padx=(0, 10))
        
        self.company_entry = tk.Entry(
            section_frame,
            textvariable=self.company_var,
            font=('Arial', 11),
            width=40
        )
        self.company_entry.grid(row=0, column=1, sticky='ew', pady=(10, 5))
        
        self.company_status = tk.Label(
            section_frame,
            text="⚪",
            font=('Arial', 12)
        )
        self.company_status.grid(row=0, column=2, padx=(10, 0), pady=(10, 5))
        
        # Site field
        tk.Label(
            section_frame,
            text="Site: *",
            font=('Arial', 11, 'bold'),
            fg='#2c3e50',
            bg='white'
        ).grid(row=1, column=0, sticky='w', pady=5, padx=(0, 10))
        
        self.site_entry = tk.Entry(
            section_frame,
            textvariable=self.site_var,
            font=('Arial', 11),
            width=40
        )
        self.site_entry.grid(row=1, column=1, sticky='ew', pady=5)
        
        self.site_status = tk.Label(
            section_frame,
            text="⚪",
            font=('Arial', 12)
        )
        self.site_status.grid(row=1, column=2, padx=(10, 0), pady=5)
        
        # Add tooltips
        create_tooltip(self.company_entry, "Ingrese el nombre de la empresa")
        create_tooltip(self.site_entry, "Ingrese el nombre del sitio o ubicación")
        
        return section_frame
        
    def create_equipment_section(self, parent):
        """Create the equipment selection section"""
        section_frame = tk.LabelFrame(
            parent,
            text="  Selección de Equipo  ",
            font=('Arial', 12, 'bold'),
            fg='#34495e',
            bg='white',
            padx=20,
            pady=15
        )
        section_frame.columnconfigure(0, weight=1)
        
        # Search field
        search_frame = tk.Frame(section_frame, bg='white')
        search_frame.grid(row=0, column=0, sticky='ew', pady=(10, 10))
        search_frame.columnconfigure(1, weight=1)
        
        tk.Label(
            search_frame,
            text="🔍 Buscar:",
            font=('Arial', 11),
            fg='#2c3e50',
            bg='white'
        ).grid(row=0, column=0, padx=(0, 10))
        
        self.search_entry = tk.Entry(
            search_frame,
            textvariable=self.search_var,
            font=('Arial', 11)
        )
        self.search_entry.grid(row=0, column=1, sticky='ew', padx=(0, 10))
        
        # Equipment combobox
        equipment_frame = tk.Frame(section_frame, bg='white')
        equipment_frame.grid(row=1, column=0, sticky='ew', pady=(0, 10))
        equipment_frame.columnconfigure(1, weight=1)
        
        tk.Label(
            equipment_frame,
            text="Equipment: *",
            font=('Arial', 11, 'bold'),
            fg='#2c3e50',
            bg='white'
        ).grid(row=0, column=0, padx=(0, 10))
        
        self.equipment_combo = ttk.Combobox(
            equipment_frame,
            textvariable=self.equipment_var,
            font=('Arial', 11),
            state='readonly',
            width=50
        )
        self.equipment_combo.grid(row=0, column=1, sticky='ew', padx=(0, 10))
        
        self.equipment_status = tk.Label(
            equipment_frame,
            text="⚪",
            font=('Arial', 12)
        )
        self.equipment_status.grid(row=0, column=2, padx=(10, 0))
        
        # Loading label
        self.loading_label = tk.Label(
            section_frame,
            text="📊 Cargando equipos...",
            font=('Arial', 10),
            fg='#f39c12',
            bg='white'
        )
        self.loading_label.grid(row=2, column=0, pady=10)
        
        # Add tooltips
        create_tooltip(self.search_entry, "Escriba para filtrar la lista de equipos")
        create_tooltip(self.equipment_combo, "Seleccione un equipo de la lista")
        
        return section_frame
        
    def create_details_section(self, parent):
        """Create the equipment details section"""
        section_frame = tk.LabelFrame(
            parent,
            text="  Información del Equipo Seleccionado  ",
            font=('Arial', 12, 'bold'),
            fg='#34495e',
            bg='white',
            padx=20,
            pady=15
        )
        section_frame.columnconfigure(1, weight=1)
        
        # Equipment type
        tk.Label(
            section_frame,
            text="Tipo de Equipo:",
            font=('Arial', 11),
            fg='#2c3e50',
            bg='white'
        ).grid(row=0, column=0, sticky='w', pady=5, padx=(10, 20))
        
        self.type_label = tk.Label(
            section_frame,
            text="-",
            font=('Arial', 11, 'bold'),
            fg='#34495e',
            bg='white',
            anchor='w'
        )
        self.type_label.grid(row=0, column=1, sticky='ew', pady=5)
        
        # Load
        tk.Label(
            section_frame,
            text="Carga:",
            font=('Arial', 11),
            fg='#2c3e50',
            bg='white'
        ).grid(row=1, column=0, sticky='w', pady=5, padx=(10, 20))
        
        self.load_label = tk.Label(
            section_frame,
            text="-",
            font=('Arial', 11, 'bold'),
            fg='#34495e',
            bg='white',
            anchor='w'
        )
        self.load_label.grid(row=1, column=1, sticky='ew', pady=5)
        
        # Test time
        tk.Label(
            section_frame,
            text="Tiempo de Prueba:",
            font=('Arial', 11),
            fg='#2c3e50',
            bg='white'
        ).grid(row=2, column=0, sticky='w', pady=5, padx=(10, 20))
        
        self.time_label = tk.Label(
            section_frame,
            text="-",
            font=('Arial', 11, 'bold'),
            fg='#34495e',
            bg='white',
            anchor='w'
        )
        self.time_label.grid(row=2, column=1, sticky='ew', pady=5)
        
        return section_frame
        
    def load_equipment_data(self):
        """Load equipment data in a separate thread"""
        def load_data():
            try:
                self.all_equipment_data = load_equipment_data()
                
                # Update UI in main thread
                self.after(0, self._on_data_loaded)
                
            except Exception as e:
                # Show error in main thread
                self.after(0, lambda: self._on_data_error(str(e)))
                
        # Start loading in background
        thread = threading.Thread(target=load_data)
        thread.daemon = True
        thread.start()
        
    def _on_data_loaded(self):
        """Handle successful data loading"""
        self.loading_label.config(text=f"✅ {len(self.all_equipment_data)} equipos cargados")
        
        # Update combobox values
        equipment_names = sorted(self.all_equipment_data.keys())
        self.equipment_combo['values'] = equipment_names
        
        # Hide loading label after a moment
        self.after(2000, lambda: self.loading_label.config(text=""))
        
    def _on_data_error(self, error_message):
        """Handle data loading error"""
        self.loading_label.config(
            text="❌ Error al cargar equipos",
            fg='#e74c3c'
        )
        
        show_error_message(
            self.winfo_toplevel(),
            "Error de Datos",
            f"No se pudieron cargar los datos de equipos:\n{error_message}"
        )
        
    def _on_company_change(self, *args):
        """Handle company field change"""
        company = self.company_var.get().strip()
        
        try:
            if company:
                self.company = validate_text_field(company, "Company", min_length=2, max_length=100)
                self.company_status.config(text="✅", fg='#27ae60')
            else:
                self.company = ""
                self.company_status.config(text="⚪", fg='#7f8c8d')
        except ValidationError:
            self.company = ""
            self.company_status.config(text="❌", fg='#e74c3c')
            
        self._notify_change()
        
    def _on_site_change(self, *args):
        """Handle site field change"""
        site = self.site_var.get().strip()
        
        try:
            if site:
                self.site = validate_text_field(site, "Site", min_length=2, max_length=100)
                self.site_status.config(text="✅", fg='#27ae60')
            else:
                self.site = ""
                self.site_status.config(text="⚪", fg='#7f8c8d')
        except ValidationError:
            self.site = ""
            self.site_status.config(text="❌", fg='#e74c3c')
            
        self._notify_change()
        
    def _on_equipment_change(self, *args):
        """Handle equipment selection change"""
        equipment_name = self.equipment_var.get().strip()
        
        if equipment_name and equipment_name in self.all_equipment_data:
            self.equipment_name = equipment_name
            self.equipment_data = self.all_equipment_data[equipment_name]
            self.equipment_status.config(text="✅", fg='#27ae60')
            
            # Update equipment details
            self.type_label.config(text=self.equipment_data.get('tipo_equipo', '-'))
            self.load_label.config(text=self.equipment_data.get('load_of_y', '-'))
            self.time_label.config(text=f"{self.equipment_data.get('time_of_test', 0)} minutos")
            
        else:
            self.equipment_name = ""
            self.equipment_data = {}
            self.equipment_status.config(text="❌", fg='#e74c3c')
            
            # Clear equipment details
            self.type_label.config(text="-")
            self.load_label.config(text="-")
            self.time_label.config(text="-")
            
        self._notify_change()
        
    def _on_search_change(self, *args):
        """Handle search field change"""
        search_text = self.search_var.get().lower().strip()
        
        if not search_text:
            # Show all equipment
            equipment_names = sorted(self.all_equipment_data.keys())
        else:
            # Filter equipment names
            equipment_names = [
                name for name in self.all_equipment_data.keys()
                if search_text in name.lower()
            ]
            equipment_names.sort()
            
        # Update combobox values
        self.equipment_combo['values'] = equipment_names
        
    def _notify_change(self):
        """Notify parent about data changes"""
        if self.on_change_callback:
            self.on_change_callback('step2_data', self.get_data(), self.is_valid())
            
    def get_data(self):
        """Get the step data"""
        return {
            'company': self.company,
            'site': self.site,
            'equipment_name': self.equipment_name,
            'equipment_data': self.equipment_data,
            'is_valid': self.is_valid()
        }
        
    def set_data(self, data):
        """Set the step data"""
        company = data.get('company', '')
        site = data.get('site', '')
        equipment_name = data.get('equipment_name', '')
        
        if company:
            self.company_var.set(company)
        if site:
            self.site_var.set(site)
        if equipment_name:
            self.equipment_var.set(equipment_name)
            
    def is_valid(self):
        """Check if the step is valid"""
        return bool(self.company and self.site and self.equipment_name and self.equipment_data)
        
    def get_validation_message(self):
        """Get validation message if step is invalid"""
        if not self.company:
            return "Por favor ingrese el nombre de la empresa"
        if not self.site:
            return "Por favor ingrese el nombre del sitio"
        if not self.equipment_name:
            return "Por favor seleccione un equipo"
        if not self.equipment_data:
            return "Los datos del equipo no están disponibles"
        return ""
