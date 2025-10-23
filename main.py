# main.py

import sys
from PySide6.QtWidgets import QApplication

# Importăm Controller-ul și View-ul din pachetele noastre
# Asigură-te că directorul 'app' conține __init__.py pentru importurile relative.
from app.controller import NotebookController
from app.view import MainWindow

def run_app():
    """Funcția principală pentru a rula aplicația Personal Notebook."""
    app = QApplication(sys.argv)
    
    # 1. Inițializarea Controller-ului. 
    # Acesta se ocupă cu inițializarea bazei de date (notebook_data.db).
    controller = NotebookController(db_path="notebook_data.db")
    
    # 2. Inițializarea View-ului (Fereastra Principală)
    main_window = MainWindow(controller)
    
    # 3. Setarea referinței la fereastra în Controller și conectarea semnalelor
    controller.set_main_window(main_window)
    
    # 4. Afișarea ferestrei principale
    main_window.show()
    
    # 5. Rulează bucla principală a aplicației
    sys.exit(app.exec())

if __name__ == "__main__":
    # Verifică dacă structura de foldere este corectă (app/controller.py, app/view.py, etc.)
    run_app()