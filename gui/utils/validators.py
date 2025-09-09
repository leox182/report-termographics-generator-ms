"""
Validation utilities for the Thermographic Report Generator GUI
"""
import os
import fitz  # PyMuPDF
from PIL import Image
import csv


class ValidationError(Exception):
    """Custom exception for validation errors"""
    pass


def validate_pdf_file(file_path):
    """
    Validate that a file is a valid PDF that can be processed
    
    Args:
        file_path (str): Path to the PDF file
        
    Returns:
        bool: True if valid
        
    Raises:
        ValidationError: If validation fails
    """
    if not file_path:
        raise ValidationError("Por favor seleccione un archivo PDF")
        
    if not os.path.exists(file_path):
        raise ValidationError("El archivo seleccionado no existe")
        
    if not file_path.lower().endswith('.pdf'):
        raise ValidationError("El archivo debe ser un PDF (.pdf)")
        
    try:
        # Try to open with PyMuPDF
        doc = fitz.open(file_path)
        if doc.page_count == 0:
            doc.close()
            raise ValidationError("El PDF no contiene páginas")
        doc.close()
        return True
    except Exception as e:
        raise ValidationError(f"Error al leer el PDF: {str(e)}")


def validate_image_file(file_path, max_size_mb=10):
    """
    Validate that a file is a valid image
    
    Args:
        file_path (str): Path to the image file
        max_size_mb (int): Maximum file size in MB
        
    Returns:
        bool: True if valid
        
    Raises:
        ValidationError: If validation fails
    """
    if not file_path:
        raise ValidationError("Por favor seleccione una imagen")
        
    if not os.path.exists(file_path):
        raise ValidationError("El archivo de imagen no existe")
        
    # Check file extension
    valid_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif']
    if not any(file_path.lower().endswith(ext) for ext in valid_extensions):
        raise ValidationError("El archivo debe ser una imagen válida (JPG, PNG, BMP, TIFF)")
        
    # Check file size
    try:
        file_size = os.path.getsize(file_path) / (1024 * 1024)  # Size in MB
        if file_size > max_size_mb:
            raise ValidationError(f"La imagen es muy grande ({file_size:.1f}MB). Máximo permitido: {max_size_mb}MB")
    except OSError:
        raise ValidationError("No se puede acceder al archivo de imagen")
        
    # Try to open with PIL
    try:
        with Image.open(file_path) as img:
            img.verify()  # Verify it's a valid image
        return True
    except Exception as e:
        raise ValidationError(f"Error al leer la imagen: {str(e)}")


def validate_text_field(text, field_name, min_length=1, max_length=100):
    """
    Validate a text field
    
    Args:
        text (str): Text to validate
        field_name (str): Name of the field for error messages
        min_length (int): Minimum length required
        max_length (int): Maximum length allowed
        
    Returns:
        str: Cleaned text
        
    Raises:
        ValidationError: If validation fails
    """
    if not text or not text.strip():
        raise ValidationError(f"El campo {field_name} es obligatorio")
        
    cleaned_text = text.strip()
    
    if len(cleaned_text) < min_length:
        raise ValidationError(f"{field_name} debe tener al menos {min_length} caracteres")
        
    if len(cleaned_text) > max_length:
        raise ValidationError(f"{field_name} no puede exceder {max_length} caracteres")
        
    return cleaned_text


def load_equipment_data(csv_path="equipos.csv"):
    """
    Load equipment data from CSV file
    
    Args:
        csv_path (str): Path to the equipment CSV file
        
    Returns:
        dict: Equipment data keyed by equipment name
        
    Raises:
        ValidationError: If CSV cannot be loaded
    """
    if not os.path.exists(csv_path):
        raise ValidationError(f"No se encontró el archivo {csv_path}")
        
    equipment_data = {}
    
    try:
        with open(csv_path, "r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Clean up the row data
                clean_row = {(k or "").strip().lower(): (v or "").strip() for k, v in row.items()}
                
                # Get equipment name
                equipment_name = (
                    clean_row.get("equipo") or 
                    clean_row.get("equipo_nombre") or 
                    clean_row.get("nombre") or 
                    clean_row.get("name") or 
                    clean_row.get("equipment") or ""
                )
                
                if equipment_name:
                    # Parse time field
                    time_str = (
                        clean_row.get("time_of_test") or 
                        clean_row.get("tiempo") or 
                        clean_row.get("minutes") or 
                        clean_row.get("tiempo_minutos") or ""
                    )
                    
                    time_val = 0
                    if time_str:
                        try:
                            time_val = int(float(time_str.replace(",", ".")))
                        except (ValueError, TypeError):
                            time_val = 0
                    
                    equipment_data[equipment_name] = {
                        "tipo_equipo": (
                            clean_row.get("tipo_equipo") or 
                            clean_row.get("tipo") or 
                            clean_row.get("equipment_type") or ""
                        ),
                        "load_of_y": (
                            clean_row.get("load_of") or 
                            clean_row.get("carga") or 
                            clean_row.get("load") or ""
                        ),
                        "time_of_test": time_val
                    }
                    
        return equipment_data
        
    except Exception as e:
        raise ValidationError(f"Error al leer el archivo de equipos: {str(e)}")


def validate_equipment_selection(equipment_name, equipment_data):
    """
    Validate that the selected equipment exists in the database
    
    Args:
        equipment_name (str): Name of the selected equipment
        equipment_data (dict): Equipment database
        
    Returns:
        dict: Equipment information
        
    Raises:
        ValidationError: If equipment not found
    """
    if not equipment_name or not equipment_name.strip():
        raise ValidationError("Por favor seleccione un equipo")
        
    equipment_name = equipment_name.strip()
    
    if equipment_name not in equipment_data:
        raise ValidationError(f"El equipo '{equipment_name}' no existe en la base de datos")
        
    return equipment_data[equipment_name]


def validate_all_data(data):
    """
    Validate all collected data before report generation
    
    Args:
        data (dict): All collected data
        
    Returns:
        bool: True if all data is valid
        
    Raises:
        ValidationError: If any validation fails
    """
    # Validate PDF
    validate_pdf_file(data.get('pdf_path', ''))
    
    # Validate text fields
    validate_text_field(data.get('company', ''), 'Company', min_length=2, max_length=100)
    validate_text_field(data.get('site', ''), 'Site', min_length=2, max_length=100)
    validate_text_field(data.get('equipment_name', ''), 'Equipment Name', min_length=2, max_length=100)
    
    # Validate equipment data exists
    if not data.get('equipment_data'):
        raise ValidationError("Información del equipo no disponible")
    
    # Validate images (diagram is optional)
    diagram_path = data.get('diagram_path', '')
    if diagram_path:  # Only validate if provided
        validate_image_file(diagram_path)
    
    # Photo is required
    validate_image_file(data.get('photo_path', ''))
    
    return True
