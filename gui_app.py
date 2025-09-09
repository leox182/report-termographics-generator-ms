"""
GUI Application Entry Point for Thermographic Report Generator
"""
import os
import sys

# Add the project root to Python path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

from gui.main_window import MainWindow


def main():
    """Main entry point for the GUI application"""
    try:
        # Check if required files exist
        required_files = ['PORTADA..pdf', 'equipos.csv']
        missing_files = []
        
        for file in required_files:
            if not os.path.exists(file):
                missing_files.append(file)
                
        if missing_files:
            print("❌ Error: Los siguientes archivos requeridos no se encontraron:")
            for file in missing_files:
                print(f"   - {file}")
            print("\nAsegúrese de que estos archivos estén en el directorio de la aplicación.")
            return
            
        # Start the GUI application
        app = MainWindow()
        app.run()
        
    except ImportError as e:
        print(f"❌ Error de importación: {e}")
        print("Asegúrese de tener todas las dependencias instaladas:")
        print("   pip install Pillow")
        
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
