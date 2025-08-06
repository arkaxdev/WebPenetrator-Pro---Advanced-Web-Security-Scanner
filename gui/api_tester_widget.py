"""
API Tester Widget - API Testing User Interface
"""

from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
import json
from modules.api_tester import APITester
import threading

class APITesterWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.api_tester = APITester()
        self.init_ui()
        
    def init_ui(self):
        """Create user interface"""
        layout = QVBoxLayout(self)
        layout.setSpacing(15)
        
        # Title
        title = QLabel("API Security Tester")
        title.setStyleSheet("""
            QLabel {
                font-size: 24px;
                font-weight: bold;
                color: #0d7377;
                margin-bottom: 10px;
            }
        """)
        layout.addWidget(title)
        
        # Input section
        input_group = QGroupBox("API Test Configuration")
        input_layout = QFormLayout()
        
        # API URL
        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText("https://api.example.com/login")
        input_layout.addRow("API URL:", self.url_input)
        
        # Username
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("admin")
        input_layout.addRow("Username:", self.username_input)
        
        # Password
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("password123")
        input_layout.addRow("Password:", self.password_input)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.test_button = QPushButton("Test API")
        self.test_button.setIcon(QIcon("assets/test.png"))
        self.test_button.clicked.connect(self.test_api)
        button_layout.addWidget(self.test_button)
        
        self.brute_force_button = QPushButton("Brute Force")
        self.brute_force_button.setIcon(QIcon("assets/brute.png"))
        self.brute_force_button.clicked.connect(self.brute_force_api)
        button_layout.addWidget(self.brute_force_button)
        
        self.clear_button = QPushButton("Clear Results")
        self.clear_button.clicked.connect(self.clear_results)
        button_layout.addWidget(self.clear_button)
        
        input_layout.addRow(button_layout)
        input_group.setLayout(input_layout)
        layout.addWidget(input_group)
        
        # Results section
        results_group = QGroupBox("Test Results")
        results_layout = QVBoxLayout()
        
        # Results tabs
        self.results_tabs = QTabWidget()
        
        # API Response tab
        self.response_tab = QTextEdit()
        self.response_tab.setReadOnly(True)
        self.response_tab.setFont(QFont("Consolas", 10))
        self.results_tabs.addTab(self.response_tab, "API Response")
        
        # Found Hashes tab
        self.hashes_tab = QTextEdit()
        self.hashes_tab.setReadOnly(True)
        self.hashes_tab.setFont(QFont("Consolas", 10))
        self.results_tabs.addTab(self.hashes_tab, "Found Hashes")
        
        # Cracked Hashes tab
        self.cracked_tab = QTextEdit()
        self.cracked_tab.setReadOnly(True)
        self.cracked_tab.setFont(QFont("Consolas", 10))
        self.results_tabs.addTab(self.cracked_tab, "Cracked Hashes")
        
        results_layout.addWidget(self.results_tabs)
        results_group.setLayout(results_layout)
        layout.addWidget(results_group)
        
        # Independent hash testing section
        hash_group = QGroupBox("Hash Cracker")
        hash_layout = QFormLayout()
        
        self.hash_input = QLineEdit()
        self.hash_input.setPlaceholderText("5d41402abc4b2a76b9719d911017c592")
        hash_layout.addRow("Hash Value:", self.hash_input)
        
        self.hash_type_combo = QComboBox()
        self.hash_type_combo.addItems(["Auto Detect", "MD5", "SHA1", "SHA256", "SHA512", "Base64"])
        hash_layout.addRow("Hash Type:", self.hash_type_combo)
        
        self.crack_hash_button = QPushButton("Crack Hash")
        self.crack_hash_button.clicked.connect(self.crack_hash)
        hash_layout.addRow(self.crack_hash_button)
        
        hash_group.setLayout(hash_layout)
        layout.addWidget(hash_group)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        layout.addWidget(self.progress_bar)
        
        # Styling
        self.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 2px solid #3a3a3a;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
                color: #ffffff;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
                color: #0d7377;
            }
            QLineEdit {
                background-color: #3a3a3a;
                border: 1px solid #555555;
                color: white;
                padding: 8px;
                border-radius: 4px;
            }
            QTextEdit {
                background-color: #2b2b2b;
                border: 1px solid #3a3a3a;
                color: #ffffff;
            }
            QPushButton {
                background-color: #0d7377;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #14a085;
            }
            QPushButton:pressed {
                background-color: #0a5d61;
            }
        """)
        
    def test_api(self):
        """Test API endpoint"""
        url = self.url_input.text().strip()
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()
        
        if not url:
            QMessageBox.warning(self, "Warning", "Please enter API URL")
            return
        
        if not username or not password:
            QMessageBox.warning(self, "Warning", "Please enter both username and password")
            return
        
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)  # Indeterminate
        self.test_button.setEnabled(False)
        
        # Run test in separate thread
        self.test_thread = threading.Thread(target=self._run_api_test, args=(url, username, password))
        self.test_thread.daemon = True
        self.test_thread.start()
        
    def _run_api_test(self, url: str, username: str, password: str):
        """Run API test in separate thread"""
        try:
            result = self.api_tester.test_api_endpoint(url, username, password)
            QTimer.singleShot(0, lambda: self._display_api_results(result))
        except Exception as e:
            QTimer.singleShot(0, lambda: self._show_error(str(e)))
        finally:
            QTimer.singleShot(0, self._test_finished)
            
    def _display_api_results(self, result: dict):
        """Display API test results"""
        # Display API response
        if result['status'] == 'success':
            response_text = f"✅ API Test Successful!\n\n"
            response_text += f"URL: {result['url']}\n"
            response_text += f"Username: {result['username']}\n\n"
            
            if result['response_data']:
                response_text += "Response Data:\n"
                response_text += "=" * 50 + "\n"
                if result['response_data']['type'] == 'json':
                    response_text += json.dumps(result['response_data']['data'], indent=2, ensure_ascii=False)
                else:
                    response_text += result['response_data']['data']
                    
                response_text += f"\n\nStatus Code: {result['response_data']['status_code']}\n"
                response_text += f"Headers: {json.dumps(result['response_data']['headers'], indent=2)}"
        else:
            response_text = f"❌ API Test Failed!\n\n"
            response_text += f"URL: {result['url']}\n"
            response_text += f"Username: {result['username']}\n"
            if result['error']:
                response_text += f"Error: {result['error']}\n"
        
        self.response_tab.setPlainText(response_text)
        
        # Display found hashes
        if result['hash_analysis']:
            hashes_text = "🔍 Found Hashes:\n\n"
            for i, hash_info in enumerate(result['hash_analysis'], 1):
                hashes_text += f"{i}. Type: {hash_info['type'].upper()}\n"
                hashes_text += f"   Hash: {hash_info['hash']}\n"
                hashes_text += f"   Position: {hash_info['position']}\n\n"
        else:
            hashes_text = "No hashes found in the response."
            
        self.hashes_tab.setPlainText(hashes_text)
        
        # Display cracked hashes
        if result['cracked_hashes']:
            cracked_text = "🔓 Cracked Hashes:\n\n"
            for i, crack_info in enumerate(result['cracked_hashes'], 1):
                cracked_text += f"{i}. Original Hash: {crack_info['original_hash']}\n"
                cracked_text += f"   Hash Type: {crack_info['hash_type'].upper()}\n"
                cracked_text += f"   Cracked Password: {crack_info['cracked_password']}\n"
                cracked_text += f"   Method: {crack_info['method']}\n\n"
        else:
            cracked_text = "No hashes were cracked."
            
        self.cracked_tab.setPlainText(cracked_text)
        
    def brute_force_api(self):
        """Brute force attack on API"""
        url = self.url_input.text().strip()
        username = self.username_input.text().strip()
        
        if not url:
            QMessageBox.warning(self, "Warning", "Please enter API URL")
            return
        
        if not username:
            QMessageBox.warning(self, "Warning", "Please enter username")
            return
        
        reply = QMessageBox.question(
            self, 
            "Confirm", 
            "Are you sure you want to perform a brute force attack?\nThis may take some time.",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.progress_bar.setVisible(True)
            self.progress_bar.setRange(0, 0)
            self.brute_force_button.setEnabled(False)
            
            self.brute_thread = threading.Thread(target=self._run_brute_force, args=(url, username))
            self.brute_thread.daemon = True
            self.brute_thread.start()
            
    def _run_brute_force(self, url: str, username: str):
        """Run brute force in separate thread"""
        try:
            result = self.api_tester.brute_force_api(url, username, 50)
            QTimer.singleShot(0, lambda: self._display_brute_force_results(result))
        except Exception as e:
            QTimer.singleShot(0, lambda: self._show_error(str(e)))
        finally:
            QTimer.singleShot(0, self._brute_force_finished)
            
    def _display_brute_force_results(self, result: dict):
        """Display brute force results"""
        if result['success']:
            response_text = f"🎯 Brute Force Successful!\n\n"
            response_text += f"URL: {result['url']}\n"
            response_text += f"Username: {result['username']}\n"
            response_text += f"Found Password: {result['found_password']}\n"
            response_text += f"Attempts: {result['attempts']}\n\n"
            
            if result['response_data']:
                response_text += "Response Data:\n"
                response_text += "=" * 50 + "\n"
                if result['response_data']['type'] == 'json':
                    response_text += json.dumps(result['response_data']['data'], indent=2, ensure_ascii=False)
                else:
                    response_text += result['response_data']['data']
        else:
            response_text = f"❌ Brute Force Failed!\n\n"
            response_text += f"URL: {result['url']}\n"
            response_text += f"Username: {result['username']}\n"
            response_text += f"Attempts: {result['attempts']}\n"
            response_text += "No valid password found in common passwords list."
            
        self.response_tab.setPlainText(response_text)
        
    def crack_hash(self):
        """Crack independent hash"""
        hash_value = self.hash_input.text().strip()
        hash_type = self.hash_type_combo.currentText().lower()
        
        if not hash_value:
            QMessageBox.warning(self, "Warning", "Please enter hash value")
            return
        
        if hash_type == "auto detect":
            hash_type = None
            
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)
        self.crack_hash_button.setEnabled(False)
        
        self.crack_thread = threading.Thread(target=self._run_hash_crack, args=(hash_value, hash_type))
        self.crack_thread.daemon = True
        self.crack_thread.start()
        
    def _run_hash_crack(self, hash_value: str, hash_type: str):
        """Run hash crack in separate thread"""
        try:
            result = self.api_tester.advanced_hash_crack(hash_value, hash_type)
            QTimer.singleShot(0, lambda: self._display_hash_crack_results(result))
        except Exception as e:
            QTimer.singleShot(0, lambda: self._show_error(str(e)))
        finally:
            QTimer.singleShot(0, self._hash_crack_finished)
            
    def _display_hash_crack_results(self, result: dict):
        """Display hash crack results"""
        if result['cracked']:
            crack_text = f"🔓 Hash Cracked Successfully!\n\n"
            crack_text += f"Original Hash: {result['hash']}\n"
            crack_text += f"Detected Type: {result['detected_type'].upper()}\n"
            crack_text += f"Cracked Password: {result['password']}\n"
            crack_text += f"Method Used: {result['method']}\n"
        else:
            crack_text = f"❌ Hash Crack Failed!\n\n"
            crack_text += f"Hash: {result['hash']}\n"
            crack_text += f"Detected Type: {result['detected_type'].upper()}\n"
            crack_text += "Unable to crack this hash with available methods."
            
        self.cracked_tab.setPlainText(crack_text)
        
    def clear_results(self):
        """Clear results"""
        self.response_tab.clear()
        self.hashes_tab.clear()
        self.cracked_tab.clear()
        
    def _test_finished(self):
        """API test finished"""
        self.progress_bar.setVisible(False)
        self.test_button.setEnabled(True)
        
    def _brute_force_finished(self):
        """Brute force finished"""
        self.progress_bar.setVisible(False)
        self.brute_force_button.setEnabled(True)
        
    def _hash_crack_finished(self):
        """Hash crack finished"""
        self.progress_bar.setVisible(False)
        self.crack_hash_button.setEnabled(True)
        
    def _show_error(self, error_msg: str):
        """Show error"""
        QMessageBox.critical(self, "Error", f"Operation failed:\n{error_msg}")
