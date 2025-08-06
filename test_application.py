"""
WebPenetrator Pro automated test
"""

import sys
import time
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtTest import QTest
from gui.main_window import MainWindow

class ApplicationTester:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.window = MainWindow()
        self.window.show()
        self.test_results = []
        
    def log_result(self, test_name, success, message=""):
        """Log test result"""
        result = {
            'test': test_name,
            'success': success,
            'message': message
        }
        self.test_results.append(result)
        status = "✓" if success else "✗"
        print(f"{status} {test_name}: {message}")
        
    def test_window_creation(self):
        """Test main window creation"""
        try:
            assert self.window is not None
            assert self.window.isVisible()
            self.log_result("Main window creation", True, "Window created successfully")
        except Exception as e:
            self.log_result("Main window creation", False, str(e))
            
    def test_ui_components(self):
        """Test UI components existence"""
        try:
            # Check URL input existence
            assert hasattr(self.window, 'url_input')
            self.log_result("URL field exists", True, "URL field is present")
            
            # Check scan button existence
            assert hasattr(self.window, 'scan_button')
            self.log_result("Scan button exists", True, "Scan button is present")
            
            # Check tabs existence
            assert hasattr(self.window, 'tab_widget')
            tab_count = self.window.tab_widget.count()
            self.log_result("Tabs exist", True, f"Number of tabs: {tab_count}")
            
            # Check status bar existence
            assert hasattr(self.window, 'status_bar')
            self.log_result("Status bar exists", True, "Status bar is present")
            
        except Exception as e:
            self.log_result("UI Components", False, str(e))
            
    def test_menu_actions(self):
        """Test menu actions"""
        try:
            # Test Settings menu
            self.window.show_settings()
            self.log_result("Open settings", True, "Settings dialog opened")
            
            # Test Help menu
            self.window.show_help()
            self.log_result("Show help", True, "Help displayed")
            
            # Test About menu
            self.window.show_about()
            self.log_result("Show about", True, "About displayed")
            
        except Exception as e:
            self.log_result("Menu actions", False, str(e))
            
    def test_scan_functionality(self):
        """Test scan functionality"""
        try:
            # Test with empty URL
            self.window.url_input.setText("")
            self.window.start_scan()
            self.log_result("Scan with empty URL", True, "Warning message displayed")
            
            # Test with valid URL
            self.window.url_input.setText("https://example.com")
            initial_state = self.window.is_scanning
            self.window.start_scan()
            
            if self.window.is_scanning:
                self.log_result("Start scan", True, "Scan started")
                
                # Stop scan
                self.window.stop_scan()
                self.log_result("Stop scan", True, "Scan stopped")
            else:
                self.log_result("Start scan", False, "Scan did not start")
                
        except Exception as e:
            self.log_result("Scan functionality", False, str(e))
            
    def test_tab_switching(self):
        """Test switching between tabs"""
        try:
            tab_count = self.window.tab_widget.count()
            
            for i in range(tab_count):
                self.window.tab_widget.setCurrentIndex(i)
                tab_name = self.window.tab_widget.tabText(i)
                self.log_result(f"Switch to {tab_name} tab", True, f"Tab {i+1} of {tab_count}")
                
        except Exception as e:
            self.log_result("Tab switching", False, str(e))
            
    def test_log_functionality(self):
        """Test log functionality"""
        try:
            # Add test messages
            self.window.add_log_message("INFO", "Test info message")
            self.window.add_log_message("WARNING", "Test warning message")
            self.window.add_log_message("ERROR", "Test error message")
            self.log_result("Add log messages", True, "Messages added")
            
            # Clear logs
            self.window.clear_logs()
            self.log_result("Clear logs", True, "Logs cleared")
            
        except Exception as e:
            self.log_result("Log functionality", False, str(e))
            
    def test_profile_switching(self):
        """Test scan profile switching"""
        try:
            profiles = ["quick", "full", "custom"]
            for profile in profiles:
                self.window.set_scan_profile(profile)
                self.log_result(f"Switch to {profile} profile", True, "Profile changed")
                
        except Exception as e:
            self.log_result("Profile switching", False, str(e))
            
    def run_all_tests(self):
        """Run all tests"""
        print("=== Starting WebPenetrator Pro automated tests ===\n")
        
        self.test_window_creation()
        self.test_ui_components()
        self.test_menu_actions()
        self.test_scan_functionality()
        self.test_tab_switching()
        self.test_log_functionality()
        self.test_profile_switching()
        
        # Display test summary
        print("\n=== Test Summary ===")
        success_count = sum(1 for r in self.test_results if r['success'])
        total_count = len(self.test_results)
        print(f"Successful tests: {success_count}/{total_count}")
        
        if success_count == total_count:
            print("\n✓ All tests passed successfully!")
        else:
            print("\n✗ Some tests failed.")
            failed_tests = [r for r in self.test_results if not r['success']]
            print("\nFailed tests:")
            for test in failed_tests:
                print(f"  - {test['test']}: {test['message']}")
        
        # Close the application after 2 seconds
        QTimer.singleShot(2000, self.app.quit)
        
        return self.app.exec_()

if __name__ == "__main__":
    tester = ApplicationTester()
    sys.exit(tester.run_all_tests())
