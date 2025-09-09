"""
Helper utilities for the Thermographic Report Generator GUI
"""
import tkinter as tk
from tkinter import filedialog, messagebox
import os
from PIL import Image, ImageTk


def create_file_selector(parent, file_types, initial_dir=None):
    """
    Create a file selection dialog
    
    Args:
        parent: Parent widget
        file_types (list): List of tuples (description, extension)
        initial_dir (str): Initial directory to open
        
    Returns:
        str: Selected file path or empty string
    """
    try:
        file_path = filedialog.askopenfilename(
            parent=parent,
            title="Seleccionar archivo",
            filetypes=file_types,
            initialdir=initial_dir or os.getcwd()
        )
        return file_path or ""
    except Exception as e:
        messagebox.showerror("Error", f"Error al seleccionar archivo: {str(e)}")
        return ""


def create_save_file_selector(parent, default_name="", file_types=None, initial_dir=None):
    """
    Create a save file selection dialog
    
    Args:
        parent: Parent widget
        default_name (str): Default filename
        file_types (list): List of tuples (description, extension)
        initial_dir (str): Initial directory to open
        
    Returns:
        str: Selected file path or empty string
    """
    if file_types is None:
        file_types = [("Archivos PDF", "*.pdf"), ("Todos los archivos", "*.*")]
    
    try:
        file_path = filedialog.asksaveasfilename(
            parent=parent,
            title="Guardar reporte como",
            defaultextension=".pdf",
            filetypes=file_types,
            initialfile=default_name,  # Cambié de initialfilename a initialfile
            initialdir=initial_dir or os.getcwd()
        )
        return file_path or ""
    except Exception as e:
        messagebox.showerror("Error", f"Error al seleccionar destino: {str(e)}")
        return ""


def show_error_message(parent, title, message):
    """
    Show an error message dialog
    """
    messagebox.showerror(title, message, parent=parent)


def show_info_message(parent, title, message):
    """
    Show an information message dialog
    """
    messagebox.showinfo(title, message, parent=parent)


def show_warning_message(parent, title, message):
    """
    Show a warning message dialog
    """
    messagebox.showwarning(title, message, parent=parent)


def ask_yes_no(parent, title, message):
    """
    Show a yes/no confirmation dialog
    
    Returns:
        bool: True if yes, False if no
    """
    return messagebox.askyesno(title, message, parent=parent)


def create_tooltip(widget, text):
    """
    Create a tooltip for a widget
    """
    def on_enter(event):
        tooltip = tk.Toplevel()
        tooltip.wm_overrideredirect(True)
        tooltip.wm_geometry(f"+{event.x_root + 10}+{event.y_root + 10}")
        
        label = tk.Label(
            tooltip,
            text=text,
            background="lightyellow",
            relief="solid",
            borderwidth=1,
            font=("Arial", 9),
            wraplength=300
        )
        label.pack()
        
        widget.tooltip = tooltip
        
    def on_leave(event):
        if hasattr(widget, 'tooltip'):
            widget.tooltip.destroy()
            del widget.tooltip
            
    widget.bind("<Enter>", on_enter)
    widget.bind("<Leave>", on_leave)


def load_and_resize_image(image_path, max_width=200, max_height=200):
    """
    Load and resize an image for display in GUI
    
    Args:
        image_path (str): Path to the image
        max_width (int): Maximum width
        max_height (int): Maximum height
        
    Returns:
        ImageTk.PhotoImage: Resized image for tkinter or None if error
    """
    try:
        if not os.path.exists(image_path):
            return None
            
        # Open and resize image
        with Image.open(image_path) as img:
            # Calculate resize ratio maintaining aspect ratio
            img_width, img_height = img.size
            ratio = min(max_width / img_width, max_height / img_height, 1.0)
            
            new_width = int(img_width * ratio)
            new_height = int(img_height * ratio)
            
            # Resize image
            resized_img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            # Convert to PhotoImage for tkinter
            return ImageTk.PhotoImage(resized_img)
            
    except Exception as e:
        print(f"Error loading image {image_path}: {e}")
        return None


def format_file_size(size_bytes):
    """
    Format file size in human readable format
    
    Args:
        size_bytes (int): Size in bytes
        
    Returns:
        str: Formatted size string
    """
    if size_bytes == 0:
        return "0 B"
    
    size_names = ["B", "KB", "MB", "GB"]
    i = 0
    
    while size_bytes >= 1024 and i < len(size_names) - 1:
        size_bytes /= 1024.0
        i += 1
        
    return f"{size_bytes:.1f} {size_names[i]}"


def get_file_info(file_path):
    """
    Get information about a file
    
    Args:
        file_path (str): Path to the file
        
    Returns:
        dict: File information or None if error
    """
    try:
        if not os.path.exists(file_path):
            return None
            
        stat = os.stat(file_path)
        
        return {
            'name': os.path.basename(file_path),
            'size': stat.st_size,
            'size_formatted': format_file_size(stat.st_size),
            'path': file_path
        }
        
    except Exception:
        return None


def center_window_on_parent(window, parent):
    """
    Center a window on its parent
    """
    window.update_idletasks()
    
    # Get parent position and size
    parent_x = parent.winfo_rootx()
    parent_y = parent.winfo_rooty()
    parent_width = parent.winfo_width()
    parent_height = parent.winfo_height()
    
    # Get window size
    window_width = window.winfo_reqwidth()
    window_height = window.winfo_reqheight()
    
    # Calculate position
    x = parent_x + (parent_width - window_width) // 2
    y = parent_y + (parent_height - window_height) // 2
    
    window.geometry(f"+{x}+{y}")


class ProgressDialog:
    """
    A progress dialog for long-running operations
    """
    
    def __init__(self, parent, title="Procesando...", message="Por favor espere..."):
        self.parent = parent
        self.dialog = tk.Toplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("400x120")
        self.dialog.resizable(False, False)
        
        # Make it modal
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Center on parent
        center_window_on_parent(self.dialog, parent)
        
        # Create UI
        self.setup_ui(message)
        
        # Prevent closing
        self.dialog.protocol("WM_DELETE_WINDOW", lambda: None)
        
    def setup_ui(self, message):
        """Setup the progress dialog UI"""
        # Message label
        self.message_label = tk.Label(
            self.dialog,
            text=message,
            font=('Arial', 11),
            wraplength=350
        )
        self.message_label.pack(pady=(20, 10))
        
        # Progress bar
        from tkinter import ttk
        self.progress = ttk.Progressbar(
            self.dialog,
            mode='indeterminate',
            length=300
        )
        self.progress.pack(pady=10)
        self.progress.start(10)
        
    def update_message(self, message):
        """Update the progress message"""
        self.message_label.config(text=message)
        self.dialog.update()
        
    def close(self):
        """Close the progress dialog"""
        self.progress.stop()
        self.dialog.grab_release()
        self.dialog.destroy()


def validate_required_files():
    """
    Validate that all required files exist in the current directory
    
    Returns:
        tuple: (bool, list) - (success, list of missing files)
    """
    required_files = ['PORTADA..pdf', 'equipos.csv']
    missing_files = []
    
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    return len(missing_files) == 0, missing_files
