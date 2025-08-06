"""
Settings Dialog - Application settings configuration
دیالوگ تنظیمات - پیکربندی تنظیمات برنامه
"""

from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
import json
import os

class SettingsDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.settings_file = "settings.json"
        self.settings = self.load_settings()
        self.init_ui()
        
    def init_ui(self):
        """Initialize settings dialog UI"""
        self.setWindowTitle("Settings")
        self.setModal(True)
        self.resize(600, 500)
        
        layout = QVBoxLayout(self)
        
        # Create tab widget
        tab_widget = QTabWidget()
        
        # General settings tab
        general_tab = self.create_general_tab()
        tab_widget.addTab(general_tab, "General")
        
        # Scanner settings tab
        scanner_tab = self.create_scanner_tab()
        tab_widget.addTab(scanner_tab, "Scanner")
        
        # Network settings tab
        network_tab = self.create_network_tab()
        tab_widget.addTab(network_tab, "Network")
        
        # Advanced settings tab
        advanced_tab = self.create_advanced_tab()
        tab_widget.addTab(advanced_tab, "Advanced")
        
        layout.addWidget(tab_widget)
        
        # Buttons
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        save_btn = QPushButton("Save")
        save_btn.clicked.connect(self.save_settings)
        button_layout.addWidget(save_btn)
        
        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
        
    def create_general_tab(self) -> QWidget:
        """Create general settings tab"""
        widget = QWidget()
        layout = QFormLayout(widget)
        
        # Theme selection
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Dark", "Light", "Auto"])
        self.theme_combo.setCurrentText(self.settings.get('theme', 'Dark'))
        layout.addRow("Theme:", self.theme_combo)
        
        # Language selection
        self.language_combo = QComboBox()
        self.language_combo.addItems(["English", "فارسی", "العربية"])
        self.language_combo.setCurrentText(self.settings.get('language', 'English'))
        layout.addRow("Language:", self.language_combo)
        
        # Auto-save reports
        self.auto_save_check = QCheckBox("Automatically save reports after scan")
        self.auto_save_check.setChecked(self.settings.get('auto_save_reports', False))
        layout.addRow(self.auto_save_check)
        
        # Report format
        self.report_format_combo = QComboBox()
        self.report_format_combo.addItems(["HTML", "PDF", "JSON", "CSV"])
        self.report_format_combo.setCurrentText(self.settings.get('default_report_format', 'HTML'))
        layout.addRow("Default Report Format:", self.report_format_combo)
        
        # Report directory
        report_dir_layout = QHBoxLayout()
        self.report_dir_edit = QLineEdit(self.settings.get('report_directory', './reports'))
        report_dir_layout.addWidget(self.report_dir_edit)
        
        browse_btn = QPushButton("Browse...")
        browse_btn.clicked.connect(self.browse_report_directory)
        report_dir_layout.addWidget(browse_btn)
        
        layout.addRow("Report Directory:", report_dir_layout)
        
        # Sound notifications
        self.sound_notifications_check = QCheckBox("Enable sound notifications")
        self.sound_notifications_check.setChecked(self.settings.get('sound_notifications', True))
        layout.addRow(self.sound_notifications_check)
        
        layout.addItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))
        
        return widget
        
    def create_scanner_tab(self) -> QWidget:
        """Create scanner settings tab"""
        widget = QWidget()
        layout = QFormLayout(widget)
        
        # Default scan profile
        self.scan_profile_combo = QComboBox()
        self.scan_profile_combo.addItems(["Quick Scan", "Full Scan", "Custom Scan"])
        self.scan_profile_combo.setCurrentText(self.settings.get('default_scan_profile', 'Full Scan'))
        layout.addRow("Default Scan Profile:", self.scan_profile_combo)
        
        # Thread count
        self.thread_spin = QSpinBox()
        self.thread_spin.setMinimum(1)
        self.thread_spin.setMaximum(50)
        self.thread_spin.setValue(self.settings.get('default_threads', 10))
        layout.addRow("Default Thread Count:", self.thread_spin)
        
        # Timeout
        self.timeout_spin = QSpinBox()
        self.timeout_spin.setMinimum(5)
        self.timeout_spin.setMaximum(300)
        self.timeout_spin.setValue(self.settings.get('request_timeout', 30))
        self.timeout_spin.setSuffix(" seconds")
        layout.addRow("Request Timeout:", self.timeout_spin)
        
        # Max crawl depth
        self.crawl_depth_spin = QSpinBox()
        self.crawl_depth_spin.setMinimum(1)
        self.crawl_depth_spin.setMaximum(10)
        self.crawl_depth_spin.setValue(self.settings.get('max_crawl_depth', 3))
        layout.addRow("Max Crawl Depth:", self.crawl_depth_spin)
        
        # Follow redirects
        self.follow_redirects_check = QCheckBox("Follow redirects by default")
        self.follow_redirects_check.setChecked(self.settings.get('follow_redirects', True))
        layout.addRow(self.follow_redirects_check)
        
        # Check subdomains
        self.check_subdomains_check = QCheckBox("Check subdomains by default")
        self.check_subdomains_check.setChecked(self.settings.get('check_subdomains', False))
        layout.addRow(self.check_subdomains_check)
        
        # Aggressive mode
        self.aggressive_mode_check = QCheckBox("Enable aggressive mode by default")
        self.aggressive_mode_check.setChecked(self.settings.get('aggressive_mode', False))
        layout.addRow(self.aggressive_mode_check)
        
        # Custom payloads
        group_box = QGroupBox("Custom Payloads")
        group_layout = QVBoxLayout()
        
        self.custom_payloads_text = QTextEdit()
        self.custom_payloads_text.setPlaceholderText("Enter custom payloads (one per line)")
        self.custom_payloads_text.setMaximumHeight(100)
        custom_payloads = self.settings.get('custom_payloads', [])
        self.custom_payloads_text.setPlainText('\n'.join(custom_payloads))
        group_layout.addWidget(self.custom_payloads_text)
        
        group_box.setLayout(group_layout)
        layout.addRow(group_box)
        
        layout.addItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))
        
        return widget
        
    def create_network_tab(self) -> QWidget:
        """Create network settings tab"""
        widget = QWidget()
        layout = QFormLayout(widget)
        
        # Proxy settings
        proxy_group = QGroupBox("Proxy Settings")
        proxy_layout = QFormLayout()
        
        self.use_proxy_check = QCheckBox("Use proxy")
        self.use_proxy_check.setChecked(self.settings.get('use_proxy', False))
        self.use_proxy_check.toggled.connect(self.toggle_proxy_settings)
        proxy_layout.addRow(self.use_proxy_check)
        
        self.proxy_host_edit = QLineEdit(self.settings.get('proxy_host', '127.0.0.1'))
        proxy_layout.addRow("Proxy Host:", self.proxy_host_edit)
        
        self.proxy_port_spin = QSpinBox()
        self.proxy_port_spin.setMinimum(1)
        self.proxy_port_spin.setMaximum(65535)
        self.proxy_port_spin.setValue(self.settings.get('proxy_port', 8080))
        proxy_layout.addRow("Proxy Port:", self.proxy_port_spin)
        
        self.proxy_auth_check = QCheckBox("Proxy requires authentication")
        self.proxy_auth_check.setChecked(self.settings.get('proxy_auth', False))
        proxy_layout.addRow(self.proxy_auth_check)
        
        self.proxy_username_edit = QLineEdit(self.settings.get('proxy_username', ''))
        proxy_layout.addRow("Username:", self.proxy_username_edit)
        
        self.proxy_password_edit = QLineEdit(self.settings.get('proxy_password', ''))
        self.proxy_password_edit.setEchoMode(QLineEdit.Password)
        proxy_layout.addRow("Password:", self.proxy_password_edit)
        
        proxy_group.setLayout(proxy_layout)
        layout.addRow(proxy_group)
        
        # User agent
        self.user_agent_edit = QLineEdit(self.settings.get('user_agent', 'WebPenetrator/1.0'))
        layout.addRow("User Agent:", self.user_agent_edit)
        
        # Custom headers
        headers_group = QGroupBox("Custom Headers")
        headers_layout = QVBoxLayout()
        
        self.custom_headers_text = QTextEdit()
        self.custom_headers_text.setPlaceholderText("Enter custom headers (Header: Value format, one per line)")
        self.custom_headers_text.setMaximumHeight(100)
        custom_headers = self.settings.get('custom_headers', {})
        headers_text = '\n'.join([f"{k}: {v}" for k, v in custom_headers.items()])
        self.custom_headers_text.setPlainText(headers_text)
        headers_layout.addWidget(self.custom_headers_text)
        
        headers_group.setLayout(headers_layout)
        layout.addRow(headers_group)
        
        # SSL/TLS settings
        self.verify_ssl_check = QCheckBox("Verify SSL certificates")
        self.verify_ssl_check.setChecked(self.settings.get('verify_ssl', False))
        layout.addRow(self.verify_ssl_check)
        
        layout.addItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))
        
        # Enable/disable proxy settings based on checkbox
        self.toggle_proxy_settings(self.use_proxy_check.isChecked())
        
        return widget
        
    def create_advanced_tab(self) -> QWidget:
        """Create advanced settings tab"""
        widget = QWidget()
        layout = QFormLayout(widget)
        
        # Rate limiting
        rate_limit_group = QGroupBox("Rate Limiting")
        rate_limit_layout = QFormLayout()
        
        self.enable_rate_limit_check = QCheckBox("Enable rate limiting")
        self.enable_rate_limit_check.setChecked(self.settings.get('enable_rate_limit', False))
        rate_limit_layout.addRow(self.enable_rate_limit_check)
        
        self.requests_per_second_spin = QSpinBox()
        self.requests_per_second_spin.setMinimum(1)
        self.requests_per_second_spin.setMaximum(100)
        self.requests_per_second_spin.setValue(self.settings.get('requests_per_second', 10))
        rate_limit_layout.addRow("Requests per second:", self.requests_per_second_spin)
        
        rate_limit_group.setLayout(rate_limit_layout)
        layout.addRow(rate_limit_group)
        
        # Logging
        logging_group = QGroupBox("Logging")
        logging_layout = QFormLayout()
        
        self.log_level_combo = QComboBox()
        self.log_level_combo.addItems(["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"])
        self.log_level_combo.setCurrentText(self.settings.get('log_level', 'INFO'))
        logging_layout.addRow("Log Level:", self.log_level_combo)
        
        self.save_logs_check = QCheckBox("Save logs to file")
        self.save_logs_check.setChecked(self.settings.get('save_logs', True))
        logging_layout.addRow(self.save_logs_check)
        
        log_dir_layout = QHBoxLayout()
        self.log_dir_edit = QLineEdit(self.settings.get('log_directory', './logs'))
        log_dir_layout.addWidget(self.log_dir_edit)
        
        browse_log_btn = QPushButton("Browse...")
        browse_log_btn.clicked.connect(self.browse_log_directory)
        log_dir_layout.addWidget(browse_log_btn)
        
        logging_layout.addRow("Log Directory:", log_dir_layout)
        
        logging_group.setLayout(logging_layout)
        layout.addRow(logging_group)
        
        # Performance
        performance_group = QGroupBox("Performance")
        performance_layout = QFormLayout()
        
        self.max_memory_spin = QSpinBox()
        self.max_memory_spin.setMinimum(100)
        self.max_memory_spin.setMaximum(8192)
        self.max_memory_spin.setValue(self.settings.get('max_memory_mb', 1024))
        self.max_memory_spin.setSuffix(" MB")
        performance_layout.addRow("Max Memory Usage:", self.max_memory_spin)
        
        self.cache_responses_check = QCheckBox("Cache responses")
        self.cache_responses_check.setChecked(self.settings.get('cache_responses', True))
        performance_layout.addRow(self.cache_responses_check)
        
        performance_group.setLayout(performance_layout)
        layout.addRow(performance_group)
        
        # Database
        db_group = QGroupBox("Database")
        db_layout = QFormLayout()
        
        self.save_to_db_check = QCheckBox("Save results to database")
        self.save_to_db_check.setChecked(self.settings.get('save_to_database', False))
        db_layout.addRow(self.save_to_db_check)
        
        self.db_path_edit = QLineEdit(self.settings.get('database_path', './webpenetrator.db'))
        db_layout.addRow("Database Path:", self.db_path_edit)
        
        db_group.setLayout(db_layout)
        layout.addRow(db_group)
        
        layout.addItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))
        
        return widget
        
    def toggle_proxy_settings(self, enabled: bool):
        """Enable/disable proxy settings"""
        self.proxy_host_edit.setEnabled(enabled)
        self.proxy_port_spin.setEnabled(enabled)
        self.proxy_auth_check.setEnabled(enabled)
        self.proxy_username_edit.setEnabled(enabled and self.proxy_auth_check.isChecked())
        self.proxy_password_edit.setEnabled(enabled and self.proxy_auth_check.isChecked())
        
        if enabled:
            self.proxy_auth_check.toggled.connect(
                lambda checked: self.proxy_username_edit.setEnabled(checked)
            )
            self.proxy_auth_check.toggled.connect(
                lambda checked: self.proxy_password_edit.setEnabled(checked)
            )
            
    def browse_report_directory(self):
        """Browse for report directory"""
        directory = QFileDialog.getExistingDirectory(
            self,
            "Select Report Directory",
            self.report_dir_edit.text()
        )
        if directory:
            self.report_dir_edit.setText(directory)
            
    def browse_log_directory(self):
        """Browse for log directory"""
        directory = QFileDialog.getExistingDirectory(
            self,
            "Select Log Directory",
            self.log_dir_edit.text()
        )
        if directory:
            self.log_dir_edit.setText(directory)
            
    def load_settings(self) -> dict:
        """Load settings from file"""
        if os.path.exists(self.settings_file):
            try:
                with open(self.settings_file, 'r') as f:
                    return json.load(f)
            except:
                pass
        
        # Return default settings
        return {
            'theme': 'Dark',
            'language': 'English',
            'auto_save_reports': False,
            'default_report_format': 'HTML',
            'report_directory': './reports',
            'sound_notifications': True,
            'default_scan_profile': 'Full Scan',
            'default_threads': 10,
            'request_timeout': 30,
            'max_crawl_depth': 3,
            'follow_redirects': True,
            'check_subdomains': False,
            'aggressive_mode': False,
            'custom_payloads': [],
            'use_proxy': False,
            'proxy_host': '127.0.0.1',
            'proxy_port': 8080,
            'proxy_auth': False,
            'proxy_username': '',
            'proxy_password': '',
            'user_agent': 'WebPenetrator/1.0',
            'custom_headers': {},
            'verify_ssl': False,
            'enable_rate_limit': False,
            'requests_per_second': 10,
            'log_level': 'INFO',
            'save_logs': True,
            'log_directory': './logs',
            'max_memory_mb': 1024,
            'cache_responses': True,
            'save_to_database': False,
            'database_path': './webpenetrator.db'
        }
        
    def save_settings(self):
        """Save settings to file"""
        # Collect all settings
        settings = {
            # General
            'theme': self.theme_combo.currentText(),
            'language': self.language_combo.currentText(),
            'auto_save_reports': self.auto_save_check.isChecked(),
            'default_report_format': self.report_format_combo.currentText(),
            'report_directory': self.report_dir_edit.text(),
            'sound_notifications': self.sound_notifications_check.isChecked(),
            
            # Scanner
            'default_scan_profile': self.scan_profile_combo.currentText(),
            'default_threads': self.thread_spin.value(),
            'request_timeout': self.timeout_spin.value(),
            'max_crawl_depth': self.crawl_depth_spin.value(),
            'follow_redirects': self.follow_redirects_check.isChecked(),
            'check_subdomains': self.check_subdomains_check.isChecked(),
            'aggressive_mode': self.aggressive_mode_check.isChecked(),
            'custom_payloads': self.custom_payloads_text.toPlainText().strip().split('\n') if self.custom_payloads_text.toPlainText().strip() else [],
            
            # Network
            'use_proxy': self.use_proxy_check.isChecked(),
            'proxy_host': self.proxy_host_edit.text(),
            'proxy_port': self.proxy_port_spin.value(),
            'proxy_auth': self.proxy_auth_check.isChecked(),
            'proxy_username': self.proxy_username_edit.text(),
            'proxy_password': self.proxy_password_edit.text(),
            'user_agent': self.user_agent_edit.text(),
            'custom_headers': self.parse_custom_headers(),
            'verify_ssl': self.verify_ssl_check.isChecked(),
            
            # Advanced
            'enable_rate_limit': self.enable_rate_limit_check.isChecked(),
            'requests_per_second': self.requests_per_second_spin.value(),
            'log_level': self.log_level_combo.currentText(),
            'save_logs': self.save_logs_check.isChecked(),
            'log_directory': self.log_dir_edit.text(),
            'max_memory_mb': self.max_memory_spin.value(),
            'cache_responses': self.cache_responses_check.isChecked(),
            'save_to_database': self.save_to_db_check.isChecked(),
            'database_path': self.db_path_edit.text()
        }
        
        # Save to file
        try:
            with open(self.settings_file, 'w') as f:
                json.dump(settings, f, indent=2)
            
            QMessageBox.information(self, "Success", "Settings saved successfully!")
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save settings: {str(e)}")
            
    def parse_custom_headers(self) -> dict:
        """Parse custom headers from text"""
        headers = {}
        text = self.custom_headers_text.toPlainText().strip()
        
        if text:
            for line in text.split('\n'):
                if ':' in line:
                    key, value = line.split(':', 1)
                    headers[key.strip()] = value.strip()
                    
        return headers
