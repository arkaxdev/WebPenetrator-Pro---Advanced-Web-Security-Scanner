"""
WebPenetrator Pro - Advanced Web Penetration Testing Framework
ابزار حرفه‌ای تست نفوذ وب با رابط گرافیکی
"""

import sys
import os
import json
import asyncio
from datetime import datetime
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWebEngineWidgets import QWebEngineView
import qdarkstyle

# Import core modules
from core.scanner_engine import ScannerEngine
from core.report_generator import ReportGenerator
from gui.main_window import MainWindow

class WebPenetratorApp(QApplication):
    def __init__(self, argv):
        super().__init__(argv)
        
        # Set application info
        self.setApplicationName("WebPenetrator Pro")
        self.setApplicationDisplayName("WebPenetrator Pro - Advanced Penetration Testing")
        self.setOrganizationName("CyberSec Research Lab")
        
        # Apply dark theme
        self.setStyleSheet(qdarkstyle.load_stylesheet_pyqt5())
        
        # Set application icon
        self.setWindowIcon(QIcon('assets/icon.png'))
        
        # Initialize main window
        self.main_window = MainWindow()
        self.main_window.show()

def main():
    """Main entry point"""
    app = WebPenetratorApp(sys.argv)
    
    # Create splash screen
    splash_pix = QPixmap(600, 400)
    splash_pix.fill(QColor(30, 30, 30))
    
    painter = QPainter(splash_pix)
    painter.setPen(QPen(QColor(0, 255, 0), 3))
    font = QFont("Arial", 24, QFont.Bold)
    painter.setFont(font)
    painter.drawText(splash_pix.rect(), Qt.AlignCenter, "WebPenetrator Pro\nLoading...")
    painter.end()
    
    splash = QSplashScreen(splash_pix)
    splash.show()
    
    # Process events
    app.processEvents()
    
    # Close splash after 2 seconds
    QTimer.singleShot(2000, splash.close)
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
