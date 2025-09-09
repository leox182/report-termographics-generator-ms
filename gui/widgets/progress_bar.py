"""
Progress Bar Widget for the Thermographic Report Generator GUI
"""
import tkinter as tk
from tkinter import ttk


class ProgressBar(tk.Frame):
    """
    Custom progress bar widget that shows current step and visual progress
    """
    
    def __init__(self, parent, total_steps=4):
        super().__init__(parent)
        self.total_steps = total_steps
        self.current_step = 1
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the progress bar UI components"""
        # Step indicator label
        self.step_label = tk.Label(
            self, 
            text=f"Paso {self.current_step} de {self.total_steps}",
            font=('Arial', 12, 'bold'),
            fg='#2c3e50'
        )
        self.step_label.pack(pady=(0, 10))
        
        # Progress bar
        self.progress = ttk.Progressbar(
            self,
            length=400,
            mode='determinate',
            style='Custom.Horizontal.TProgressbar'
        )
        self.progress.pack(fill='x', padx=10)
        
        # Configure custom style
        self.setup_style()
        self.update_progress()
        
    def setup_style(self):
        """Configure custom style for the progress bar"""
        style = ttk.Style()
        style.configure(
            'Custom.Horizontal.TProgressbar',
            background='#3498db',
            troughcolor='#ecf0f1',
            borderwidth=1,
            lightcolor='#3498db',
            darkcolor='#2980b9'
        )
        
    def update_progress(self):
        """Update the progress bar based on current step"""
        progress_value = (self.current_step / self.total_steps) * 100
        self.progress['value'] = progress_value
        self.step_label.config(text=f"Paso {self.current_step} de {self.total_steps}")
        
    def set_step(self, step):
        """Set the current step and update the display"""
        if 1 <= step <= self.total_steps:
            self.current_step = step
            self.update_progress()
            
    def next_step(self):
        """Advance to the next step"""
        if self.current_step < self.total_steps:
            self.current_step += 1
            self.update_progress()
            return True
        return False
        
    def previous_step(self):
        """Go back to the previous step"""
        if self.current_step > 1:
            self.current_step -= 1
            self.update_progress()
            return True
        return False
        
    def get_current_step(self):
        """Get the current step number"""
        return self.current_step
