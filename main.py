import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QTimer, QEventLoop
from ui.main_window import MainWindow, SplashScreen

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    splash = SplashScreen()
    splash.show()
    
    loop = QEventLoop()
    QTimer.singleShot(2500, loop.quit)
    app.processEvents()
    loop.exec()

    main_window = MainWindow()
    
    splash.close()
    
    main_window.showMaximized()
    
    sys.exit(app.exec())