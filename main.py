import sys
import os

# Add project root to path so imports work
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from controllers.app_controller import AppController
from views.main_window import MainWindow

if __name__ == "__main__":
    controller = AppController()
    app = MainWindow(controller)
    app.mainloop()
