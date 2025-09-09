"""
Main Window for the Thermographic Report Generator GUI
"""
import tkinter as tk
from tkinter import ttk, messagebox
import os
import sys
import threading
from datetime import datetime

# Add the project root to Python path for imports
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from gui.widgets.progress_bar import ProgressBar
from gui.steps.step1_pdf import Step1PDF
from gui.steps.step2_project import Step2Project
from gui.steps.step3_diagram import Step3Diagram
from gui.steps.step4_photo import Step4Photo
from gui.utils.validators import validate_all_data, ValidationError
from gui.utils.helpers import ProgressDialog, show_error_message, show_info_message, ask_yes_no, create_save_file_selector

# Import core logic
import core_logic


class MainWindow:
    """
    Main application window that manages the step-by-step report generation process
    """
    
    def __init__(self):
        self.root = tk.Tk()
        self.current_step = 1
        self.total_steps = 4
        
        # Data storage for collected information
        self.data = {
            'pdf_path': '',
            'company': '',
            'site': '',
            'equipment_name': '',
            'equipment_data': {},
            'diagram_path': '',
            'skip_diagram': False,
            'photo_path': '',
            'photo_description': ''
        }
        
        # Step instances
        self.steps = {}
        self.current_step_widget = None
        
        self.setup_window()
        self.setup_ui()
        
    def setup_window(self):
        """Configure the main window properties"""
        self.root.title("Generador de Reportes Termográficos")
        self.root.geometry("800x600")
        self.root.minsize(700, 500)
        
        # Center the window on screen
        self.center_window()
        
        # Configure window closing
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Set window icon (if available)
        try:
            # You can add an icon file here if desired
            pass
        except:
            pass
            
    def center_window(self):
        """Center the window on the screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
    def setup_ui(self):
        """Setup the main user interface"""
        # Configure grid weights for responsive design
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=0)  # Header
        self.root.rowconfigure(1, weight=0)  # Progress bar
        self.root.rowconfigure(2, weight=1)  # Content area
        self.root.rowconfigure(3, weight=0)  # Navigation buttons
        
        # Header
        self.create_header()
        
        # Progress bar
        self.create_progress_bar()
        
        # Content area
        self.create_content_area()
        
        # Navigation buttons
        self.create_navigation()
        
        # Load initial step
        self.load_current_step()
        
    def create_header(self):
        """Create the header section"""
        header_frame = tk.Frame(self.root, bg='#34495e', height=80)
        header_frame.grid(row=0, column=0, sticky='ew')
        header_frame.grid_propagate(False)
        
        # Title
        title_label = tk.Label(
            header_frame,
            text="Generador de Reportes Termográficos",
            font=('Arial', 18, 'bold'),
            fg='white',
            bg='#34495e'
        )
        title_label.pack(expand=True)
        
    def create_progress_bar(self):
        """Create the progress bar section"""
        progress_frame = tk.Frame(self.root, bg='#ecf0f1', height=80)
        progress_frame.grid(row=1, column=0, sticky='ew', padx=20, pady=10)
        progress_frame.grid_propagate(False)
        
        self.progress_bar = ProgressBar(progress_frame, self.total_steps)
        self.progress_bar.pack(expand=True, fill='both')
        
    def create_content_area(self):
        """Create the main content area with scrollbar"""
        # Content frame with border
        content_border = tk.Frame(self.root, bg='#bdc3c7', padx=2, pady=2)
        content_border.grid(row=2, column=0, sticky='nsew', padx=20, pady=(0, 10))
        
        # Create canvas and scrollbar for scrollable content
        canvas = tk.Canvas(content_border, bg='white', highlightthickness=0)
        scrollbar = ttk.Scrollbar(content_border, orient='vertical', command=canvas.yview)
        
        # Configure canvas scrolling
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Pack canvas and scrollbar
        canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Create the actual content frame inside the canvas
        self.content_frame = tk.Frame(canvas, bg='white')
        canvas_window = canvas.create_window((0, 0), window=self.content_frame, anchor='nw')
        
        # Configure content frame grid
        self.content_frame.columnconfigure(0, weight=1)
        self.content_frame.rowconfigure(0, weight=1)
        
        # Bind events for proper scrolling behavior
        def configure_scroll_region(event=None):
            canvas.configure(scrollregion=canvas.bbox('all'))
            
        def configure_canvas_width(event=None):
            canvas_width = event.width
            canvas.itemconfig(canvas_window, width=canvas_width)
            
        def on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
            
        # Bind events
        self.content_frame.bind('<Configure>', configure_scroll_region)
        canvas.bind('<Configure>', configure_canvas_width)
        
        # Bind mouse wheel to canvas for scrolling
        canvas.bind('<MouseWheel>', on_mousewheel)
        
        # Also bind mouse wheel to the main window when mouse is over content
        def bind_mousewheel(event):
            canvas.bind_all('<MouseWheel>', on_mousewheel)
            
        def unbind_mousewheel(event):
            canvas.unbind_all('<MouseWheel>')
            
        canvas.bind('<Enter>', bind_mousewheel)
        canvas.bind('<Leave>', unbind_mousewheel)
        
        # Store references
        self.content_canvas = canvas
        self.content_scrollbar = scrollbar
        
    def create_navigation(self):
        """Create the navigation buttons"""
        nav_frame = tk.Frame(self.root, bg='#ecf0f1', height=60)
        nav_frame.grid(row=3, column=0, sticky='ew', padx=20, pady=(0, 20))
        nav_frame.grid_propagate(False)
        
        # Configure nav frame grid
        nav_frame.columnconfigure(0, weight=1)
        nav_frame.columnconfigure(1, weight=0)
        nav_frame.columnconfigure(2, weight=0)
        nav_frame.columnconfigure(3, weight=0)
        
        # Previous button
        self.btn_previous = tk.Button(
            nav_frame,
            text="← Anterior",
            command=self.previous_step,
            font=('Arial', 10),
            padx=20,
            pady=8,
            state='disabled'
        )
        self.btn_previous.grid(row=0, column=1, padx=(0, 10))
        
        # Next button
        self.btn_next = tk.Button(
            nav_frame,
            text="Siguiente →",
            command=self.next_step,
            font=('Arial', 10),
            bg='#3498db',
            fg='white',
            padx=20,
            pady=8,
            state='disabled'
        )
        self.btn_next.grid(row=0, column=2, padx=(0, 10))
        
        # Generate report button
        self.btn_generate = tk.Button(
            nav_frame,
            text="🔥 Generar Reporte",
            command=self.generate_report,
            font=('Arial', 10, 'bold'),
            bg='#e74c3c',
            fg='white',
            padx=20,
            pady=8,
            state='disabled'
        )
        self.btn_generate.grid(row=0, column=3)
        
        nav_frame.grid_rowconfigure(0, weight=1)
        
    def load_current_step(self):
        """Load the current step content"""
        # Clear content frame
        for widget in self.content_frame.winfo_children():
            widget.destroy()
            
        # Update progress bar
        self.progress_bar.set_step(self.current_step)
        
        # Create step widget
        if self.current_step == 1:
            self.current_step_widget = Step1PDF(
                self.content_frame, 
                on_change_callback=self.on_step_data_change
            )
        elif self.current_step == 2:
            self.current_step_widget = Step2Project(
                self.content_frame,
                on_change_callback=self.on_step_data_change
            )
        elif self.current_step == 3:
            self.current_step_widget = Step3Diagram(
                self.content_frame,
                on_change_callback=self.on_step_data_change
            )
        elif self.current_step == 4:
            self.current_step_widget = Step4Photo(
                self.content_frame,
                on_change_callback=self.on_step_data_change
            )
            
        # Pack the step widget
        if self.current_step_widget:
            self.current_step_widget.pack(fill='both', expand=True)
            
            # Restore data if available
            self.current_step_widget.set_data(self.data)
            
        # Store step reference
        self.steps[self.current_step] = self.current_step_widget
        
        # Update scroll region after widget is packed
        self.root.after(100, self._update_scroll_region)
            
        # Update navigation buttons
        self.update_navigation_buttons()
        
    def _update_scroll_region(self):
        """Update the scroll region of the canvas"""
        self.content_frame.update_idletasks()
        self.content_canvas.configure(scrollregion=self.content_canvas.bbox('all'))
        # Reset scroll position to top
        self.content_canvas.yview_moveto(0)
        
    def get_step_title(self):
        """Get the title for the current step"""
        titles = {
            1: "Seleccione el reporte de termografía original",
            2: "Información del proyecto y equipo",
            3: "Carga del diagrama unifilar",
            4: "Carga de foto durante la prueba"
        }
        return titles.get(self.current_step, f"Paso {self.current_step}")
        
    def get_step_description(self):
        """Get the description for the current step"""
        descriptions = {
            1: "Seleccione el archivo PDF que contiene los datos termográficos originales obtenidos durante la prueba",
            2: "Ingrese la información de la empresa, sitio y seleccione el equipo desde la lista precargada",
            3: "Seleccione la imagen del diagrama unifilar del equipo. Esta imagen aparecerá en la página 3 del reporte",
            4: "Seleccione la fotografía tomada durante la ejecución de la prueba termográfica. Esta imagen aparecerá en la página 4 del reporte junto con el análisis"
        }
        return descriptions.get(self.current_step, f"Descripción del paso {self.current_step}")
        
    def update_navigation_buttons(self):
        """Update the state of navigation buttons"""
        # Previous button
        if self.current_step > 1:
            self.btn_previous.config(state='normal')
        else:
            self.btn_previous.config(state='disabled')
            
        # Next button - enabled based on current step validation
        if self.current_step_widget and self.current_step_widget.is_valid():
            if self.current_step < self.total_steps:
                self.btn_next.config(state='normal', bg='#3498db', fg='white')
            else:
                self.btn_next.config(state='disabled')
        else:
            self.btn_next.config(state='disabled', bg='#bdc3c7', fg='#7f8c8d')
            
        # Generate button - only enabled on last step with all validation passed
        if self.current_step == self.total_steps and self.is_all_data_valid():
            self.btn_generate.config(state='normal', bg='#e74c3c', fg='white')
        else:
            self.btn_generate.config(state='disabled', bg='#bdc3c7', fg='#7f8c8d')
            
    def on_step_data_change(self, data_key, data_value, is_valid):
        """Handle data change from step widgets"""
        # Update main data storage
        if data_key == 'pdf_path':
            self.data['pdf_path'] = data_value
        elif data_key == 'step2_data':
            if isinstance(data_value, dict):
                self.data.update({
                    'company': data_value.get('company', ''),
                    'site': data_value.get('site', ''),
                    'equipment_name': data_value.get('equipment_name', ''),
                    'equipment_data': data_value.get('equipment_data', {})
                })
        elif data_key == 'diagram_data':
            if isinstance(data_value, dict):
                self.data.update({
                    'diagram_path': data_value.get('diagram_path', ''),
                    'skip_diagram': data_value.get('skip_diagram', False)
                })
        elif data_key == 'photo_data':
            if isinstance(data_value, dict):
                self.data.update({
                    'photo_path': data_value.get('photo_path', ''),
                    'photo_description': data_value.get('photo_description', '')
                })
                
        # Update navigation buttons
        self.update_navigation_buttons()
        
    def is_all_data_valid(self):
        """Check if all collected data is valid"""
        try:
            validate_all_data(self.data)
            return True
        except (ValidationError, Exception):
            return False
            
    def previous_step(self):
        """Go to the previous step"""
        if self.current_step > 1:
            # Save current step data
            if self.current_step_widget:
                self.data.update(self.current_step_widget.get_data())
                
            self.current_step -= 1
            self.load_current_step()
            
    def next_step(self):
        """Go to the next step"""
        if self.current_step < self.total_steps:
            # Validate current step
            if not self.current_step_widget or not self.current_step_widget.is_valid():
                message = "Por favor complete todos los campos requeridos antes de continuar."
                if self.current_step_widget:
                    validation_msg = self.current_step_widget.get_validation_message()
                    if validation_msg:
                        message = validation_msg
                        
                show_error_message(self.root, "Validación", message)
                return
            
            # Save current step data
            self.data.update(self.current_step_widget.get_data())
            
            self.current_step += 1
            self.load_current_step()
            
    def generate_report(self):
        """Generate the thermographic report"""
        try:
            # Final validation
            if not self.is_all_data_valid():
                show_error_message(
                    self.root, 
                    "Datos Incompletos",
                    "Por favor complete todos los pasos antes de generar el reporte."
                )
                return
            
            # Ask user where to save the report
            equipment_name = self.data.get('equipment_name', 'reporte')
            default_filename = f"reporte_termografico_{equipment_name}.pdf"
            
            save_path = create_save_file_selector(
                self.root,
                default_name=default_filename,
                file_types=[("Archivos PDF", "*.pdf"), ("Todos los archivos", "*.*")],
                initial_dir=os.getcwd()
            )
            
            if not save_path:
                # User cancelled the save dialog
                return
                
            # Store the selected path
            self.final_report_path = save_path
                
            # Confirm generation
            if not ask_yes_no(
                self.root,
                "Generar Reporte",
                f"¿Está seguro que desea generar el reporte termográfico?\n\n"
                f"El archivo se guardará en:\n{save_path}"
            ):
                return
                
            # Show progress dialog
            progress = ProgressDialog(
                self.root,
                "Generando Reporte",
                "Procesando datos y generando el reporte PDF..."
            )
            
            # Generate report in background thread
            def generate_in_background():
                try:
                    # Call core logic functions
                    self._generate_report_core()
                    
                    # Success - update UI in main thread
                    self.root.after(0, lambda: self._on_generation_success(progress))
                    
                except Exception as e:
                    # Error - update UI in main thread
                    self.root.after(0, lambda: self._on_generation_error(progress, str(e)))
                    
            thread = threading.Thread(target=generate_in_background)
            thread.daemon = True
            thread.start()
            
        except Exception as e:
            show_error_message(
                self.root,
                "Error",
                f"Error al iniciar la generación del reporte:\n{str(e)}"
            )
        
    def on_closing(self):
        """Handle window closing event"""
        if messagebox.askokcancel("Salir", "¿Está seguro que desea cerrar la aplicación?"):
            self.root.destroy()
            
    def _generate_report_core(self):
        """Generate the report using core logic"""
        # Create temporary portada file
        portada_temp = "portada_temp.pdf"
        fecha_actual = datetime.now().strftime("%Y-%m-%d")
        
        # Create portada with data
        core_logic.crear_portada_con_bloque(
            "PORTADA..pdf",
            self.data['company'],
            self.data['site'],
            self.data['equipment_name'],
            fecha_actual,
            portada_temp,
            self.data.get('diagram_path') if not self.data.get('skip_diagram', False) else None
        )
        
        # Use the user-selected path for the final report
        # (self.final_report_path was set in generate_report method)
        
        core_logic.unir_pdfs_con_pagina4(
            portada_temp,
            self.data['pdf_path'],
            self.data['equipment_data'].get('tipo_equipo', ''),
            self.data['photo_path'],
            self.final_report_path,
            self.data['equipment_name'],
            self.data['equipment_data'].get('time_of_test', 0)
        )
        
        # Add additional information to page 2
        doc_final = core_logic.fitz.open(self.final_report_path)
        if len(doc_final) > 1:
            x_coord, y_coord = 35, 600
            load_of_y = self.data['equipment_data'].get('load_of_y', '')
            time_of_test = self.data['equipment_data'].get('time_of_test', 0)
            
            doc_final[1].insert_text(
                (x_coord, y_coord), 
                f"LOAD OF: {load_of_y}", 
                fontsize=12, 
                fontname="Times-Bold"
            )
            doc_final[1].insert_text(
                (x_coord, y_coord + 15), 
                f"TIME OF TEST: {time_of_test} minutes", 
                fontsize=12, 
                fontname="Times-Bold"
            )
            
            y_coord += 50
            doc_final[1].insert_text(
                (x_coord, y_coord), 
                "First record: Start of the test.", 
                fontsize=12, 
                fontname="Times-Roman"
            )
            doc_final[1].insert_text(
                (x_coord, y_coord + 20), 
                f"Second record: {time_of_test//2} minutes from the start of the test.", 
                fontsize=12, 
                fontname="Times-Roman"
            )
            doc_final[1].insert_text(
                (x_coord, y_coord + 40), 
                f"Third record: {time_of_test} minutes from the start of the test.", 
                fontsize=12, 
                fontname="Times-Roman"
            )
            
            temp_path = self.final_report_path.replace(".pdf", "_temp.pdf")
            doc_final.save(temp_path)
            doc_final.close()
            
            os.remove(self.final_report_path)
            os.rename(temp_path, self.final_report_path)
        else:
            doc_final.close()
            
        # Add footer to all pages
        core_logic.agregar_footer_a_todas_paginas(
            self.final_report_path, 
            self.data['equipment_name']
        )
        
        # Clean up temporary file
        if os.path.exists(portada_temp):
            os.remove(portada_temp)
            
    def _on_generation_success(self, progress):
        """Handle successful report generation"""
        progress.close()
        
        # Get the directory and filename separately for better display
        report_dir = os.path.dirname(self.final_report_path)
        report_name = os.path.basename(self.final_report_path)
        
        show_info_message(
            self.root,
            "✅ Reporte Generado Exitosamente",
            f"El reporte termográfico se ha generado correctamente:\n\n"
            f"📁 Carpeta: {report_dir}\n"
            f"📄 Archivo: {report_name}\n\n"
            f"Ruta completa:\n{self.final_report_path}"
        )
        
        # Ask if user wants to open the file
        if ask_yes_no(self.root, "Abrir Reporte", "¿Desea abrir el reporte generado ahora?"):
            try:
                os.startfile(self.final_report_path)
            except Exception as e:
                show_error_message(
                    self.root,
                    "Error",
                    f"No se pudo abrir el archivo:\n{str(e)}"
                )
                
    def _on_generation_error(self, progress, error_message):
        """Handle report generation error"""
        progress.close()
        
        show_error_message(
            self.root,
            "Error al Generar Reporte",
            f"Ocurrió un error durante la generación del reporte:\n\n{error_message}"
        )
            
            
    def run(self):
        """Start the GUI application"""
        self.root.mainloop()


if __name__ == "__main__":
    app = MainWindow()
    app.run()
