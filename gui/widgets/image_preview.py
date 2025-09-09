"""
Image Preview Widget for the Thermographic Report Generator GUI
"""
import tkinter as tk
from tkinter import ttk
import os
from gui.utils.helpers import load_and_resize_image, get_file_info


class ImagePreview(tk.Frame):
    """
    A widget to display image previews with information
    """
    
    def __init__(self, parent, max_width=200, max_height=150):
        """
        Initialize the image preview widget
        
        Args:
            parent: Parent widget
            max_width: Maximum width for preview
            max_height: Maximum height for preview
        """
        super().__init__(parent)
        
        self.max_width = max_width
        self.max_height = max_height
        self.current_image_path = ""
        self.photo_image = None
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the image preview UI"""
        # Configure grid
        self.columnconfigure(0, weight=1)
        
        # Preview frame with border
        self.preview_frame = tk.Frame(
            self,
            relief='sunken',
            bd=2,
            bg='#f8f9fa',
            width=self.max_width + 20,
            height=self.max_height + 20
        )
        self.preview_frame.grid(row=0, column=0, pady=(0, 10))
        self.preview_frame.grid_propagate(False)
        
        # Image label
        self.image_label = tk.Label(
            self.preview_frame,
            text="Sin imagen",
            font=('Arial', 10),
            fg='#6c757d',
            bg='#f8f9fa'
        )
        self.image_label.place(relx=0.5, rely=0.5, anchor='center')
        
        # Image info label
        self.info_label = tk.Label(
            self,
            text="",
            font=('Arial', 9),
            fg='#6c757d'
        )
        self.info_label.grid(row=1, column=0, pady=(5, 0))
        
    def set_image(self, image_path):
        """
        Set and display an image preview
        
        Args:
            image_path (str): Path to the image file
        """
        self.current_image_path = image_path
        
        if not image_path or not os.path.exists(image_path):
            self.clear_image()
            return
            
        try:
            # Load and resize image
            self.photo_image = load_and_resize_image(
                image_path, 
                self.max_width, 
                self.max_height
            )
            
            if self.photo_image:
                # Display image
                self.image_label.config(
                    image=self.photo_image,
                    text="",
                    bg='#f8f9fa'
                )
                
                # Update info
                file_info = get_file_info(image_path)
                if file_info:
                    info_text = f"{file_info['name']} ({file_info['size_formatted']})"
                    self.info_label.config(text=info_text)
                else:
                    self.info_label.config(text=os.path.basename(image_path))
                    
            else:
                self.show_error("Error al cargar la imagen")
                
        except Exception as e:
            self.show_error(f"Error: {str(e)}")
            
    def clear_image(self):
        """Clear the image preview"""
        self.current_image_path = ""
        self.photo_image = None
        
        self.image_label.config(
            image="",
            text="Sin imagen",
            bg='#f8f9fa'
        )
        self.info_label.config(text="")
        
    def show_error(self, message):
        """Show an error message in the preview area"""
        self.photo_image = None
        self.image_label.config(
            image="",
            text=message,
            fg='#dc3545',
            bg='#f8f9fa'
        )
        
    def get_image_path(self):
        """Get the current image path"""
        return self.current_image_path
        
    def has_image(self):
        """Check if an image is currently loaded"""
        return bool(self.current_image_path and os.path.exists(self.current_image_path))
