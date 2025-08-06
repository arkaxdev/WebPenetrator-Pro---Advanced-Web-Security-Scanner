"""
Main Window GUI for WebPenetrator Pro
رابط گرافیکی اصلی برنامه
"""

from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtChart import *
import asyncio
import threading
from datetime import datetime

from core.scanner_engine import ScannerEngine
from core.report_generator import ReportGenerator
from gui.dashboard_widget import DashboardWidget
from gui.settings_dialog import SettingsDialog
from gui.results_table import ResultsTable
from gui.api_tester_widget import APITesterWidget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.scanner = ScannerEngine()
        self.report_generator = ReportGenerator()
        self.scan_thread = None
        self.is_scanning = False
        
        self.init_ui()
        self.setup_connections()
        
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("WebPenetrator Pro - Advanced Web Security Scanner")
        self.setGeometry(100, 100, 1400, 900)
        
        # Set window icon
        self.setWindowIcon(QIcon('assets/icon.png'))
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(10, 10, 10, 10)
        
        # Create toolbar
        self.create_toolbar()
        
        # Create menu bar
        self.create_menu_bar()
        
        # URL input section
        url_section = self.create_url_section()
        main_layout.addWidget(url_section)
        
        # Create tab widget for different views
        self.tab_widget = QTabWidget()
        self.tab_widget.setTabPosition(QTabWidget.North)
        
        # Dashboard tab
        self.dashboard = DashboardWidget()
        self.tab_widget.addTab(self.dashboard, QIcon("assets/dashboard.png"), "Dashboard")
        
        # Results tab
        self.results_table = ResultsTable()
        self.tab_widget.addTab(self.results_table, QIcon("assets/results.png"), "Scan Results")
        
        # Vulnerabilities chart tab
        self.vuln_chart = self.create_vulnerability_chart()
        self.tab_widget.addTab(self.vuln_chart, QIcon("assets/chart.png"), "Analytics")
        
        # Logs tab
        self.log_viewer = self.create_log_viewer()
        self.tab_widget.addTab(self.log_viewer, QIcon("assets/logs.png"), "Logs")
        
        # API Tester tab
        self.api_tester = APITesterWidget()
        self.tab_widget.addTab(self.api_tester, QIcon("assets/api.png"), "API Tester")
        
        main_layout.addWidget(self.tab_widget)
        
        # Status bar
        self.create_status_bar()
        
        # Apply custom stylesheet
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1e1e1e;
            }
            QTabWidget::pane {
                border: 1px solid #3a3a3a;
                background-color: #2b2b2b;
            }
            QTabBar::tab {
                background-color: #3a3a3a;
                color: #ffffff;
                padding: 8px 16px;
                margin-right: 2px;
            }
            QTabBar::tab:selected {
                background-color: #0d7377;
                color: #ffffff;
            }
            QTabBar::tab:hover {
                background-color: #4a4a4a;
            }
            QPushButton {
                background-color: #0d7377;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #14a085;
            }
            QPushButton:pressed {
                background-color: #0a5d61;
            }
            QPushButton:disabled {
                background-color: #4a4a4a;
                color: #888888;
            }
            QLineEdit {
                background-color: #3a3a3a;
                border: 1px solid #555555;
                color: white;
                padding: 8px;
                border-radius: 4px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border: 2px solid #0d7377;
            }
        """)

    def new_scan(self):
        """Start a new scan - stub implementation"""
        # TODO: Implement the new scan functionality
        pass

        
    def create_toolbar(self):
        """Create main toolbar"""
        toolbar = self.addToolBar("Main Toolbar")
        toolbar.setMovable(False)
        toolbar.setIconSize(QSize(32, 32))
        
        # New scan action
        new_scan_action = QAction(QIcon("assets/new_scan.png"), "New Scan", self)
        new_scan_action.setShortcut("Ctrl+N")
        new_scan_action.triggered.connect(self.new_scan)
        toolbar.addAction(new_scan_action)
        
        # Start/Stop scan action
        self.scan_action = QAction(QIcon("assets/start.png"), "Start Scan", self)
        self.scan_action.setShortcut("F5")
        self.scan_action.triggered.connect(self.toggle_scan)
        toolbar.addAction(self.scan_action)
        
        toolbar.addSeparator()
        
        # Export report action
        export_action = QAction(QIcon("assets/export.png"), "Export Report", self)
        export_action.setShortcut("Ctrl+E")
        export_action.triggered.connect(self.export_report)
        toolbar.addAction(export_action)
        
        # Settings action
        settings_action = QAction(QIcon("assets/settings.png"), "Settings", self)
        settings_action.setShortcut("Ctrl+,")
        settings_action.triggered.connect(self.show_settings)
        toolbar.addAction(settings_action)
        
        toolbar.addSeparator()
        
        # Help action
        help_action = QAction(QIcon("assets/help.png"), "Help", self)
        help_action.setShortcut("F1")
        help_action.triggered.connect(self.show_help)
        toolbar.addAction(help_action)
        
    def create_menu_bar(self):
        """Create menu bar"""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("&File")
        
        new_scan_action = QAction("&New Scan", self)
        new_scan_action.setShortcut("Ctrl+N")
        new_scan_action.triggered.connect(self.new_scan)
        file_menu.addAction(new_scan_action)
        
        file_menu.addSeparator()
        
        import_action = QAction("&Import Results...", self)
        import_action.setShortcut("Ctrl+I")
        import_action.triggered.connect(self.import_results)
        file_menu.addAction(import_action)
        
        export_action = QAction("&Export Report...", self)
        export_action.setShortcut("Ctrl+E")
        export_action.triggered.connect(self.export_report)
        file_menu.addAction(export_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("E&xit", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Scan menu
        scan_menu = menubar.addMenu("&Scan")
        
        start_scan_action = QAction("&Start Scan", self)
        start_scan_action.setShortcut("F5")
        start_scan_action.triggered.connect(self.start_scan)
        scan_menu.addAction(start_scan_action)
        
        stop_scan_action = QAction("S&top Scan", self)
        stop_scan_action.setShortcut("Shift+F5")
        stop_scan_action.triggered.connect(self.stop_scan)
        scan_menu.addAction(stop_scan_action)
        
        scan_menu.addSeparator()
        
        # Scan profiles submenu
        profiles_menu = scan_menu.addMenu("Scan &Profiles")
        
        quick_scan_action = QAction("&Quick Scan", self)
        quick_scan_action.triggered.connect(lambda: self.set_scan_profile("quick"))
        profiles_menu.addAction(quick_scan_action)
        
        full_scan_action = QAction("&Full Scan", self)
        full_scan_action.triggered.connect(lambda: self.set_scan_profile("full"))
        profiles_menu.addAction(full_scan_action)
        
        custom_scan_action = QAction("&Custom Scan", self)
        custom_scan_action.triggered.connect(lambda: self.set_scan_profile("custom"))
        profiles_menu.addAction(custom_scan_action)
        
        # Tools menu
        tools_menu = menubar.addMenu("&Tools")
        
        crawler_action = QAction("&Web Crawler", self)
        crawler_action.triggered.connect(self.show_crawler)
        tools_menu.addAction(crawler_action)
        
        fuzzer_action = QAction("&Fuzzer", self)
        fuzzer_action.triggered.connect(self.show_fuzzer)
        tools_menu.addAction(fuzzer_action)
        
        encoder_action = QAction("&Encoder/Decoder", self)
        encoder_action.triggered.connect(self.show_encoder)
        tools_menu.addAction(encoder_action)
        
        tools_menu.addSeparator()
        
        settings_action = QAction("&Settings", self)
        settings_action.setShortcut("Ctrl+,")
        settings_action.triggered.connect(self.show_settings)
        tools_menu.addAction(settings_action)
        
        # Help menu
        help_menu = menubar.addMenu("&Help")
        
        documentation_action = QAction("&Documentation", self)
        documentation_action.setShortcut("F1")
        documentation_action.triggered.connect(self.show_documentation)
        help_menu.addAction(documentation_action)
        
        help_menu.addSeparator()
        
        about_action = QAction("&About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
        
    def create_url_section(self):
        """Create URL input section"""
        group_box = QGroupBox("Target Configuration")
        layout = QVBoxLayout()
        
        # URL input row
        url_layout = QHBoxLayout()
        
        url_label = QLabel("Target URL:")
        url_label.setStyleSheet("color: #ffffff; font-weight: bold;")
        url_layout.addWidget(url_label)
        
        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText("Enter target URL (e.g., https://example.com)")
        self.url_input.returnPressed.connect(self.start_scan)
        url_layout.addWidget(self.url_input)
        
        # Scan profile combo
        self.profile_combo = QComboBox()
        self.profile_combo.addItems(["Quick Scan", "Full Scan", "Custom Scan"])
        self.profile_combo.setMinimumWidth(150)
        url_layout.addWidget(self.profile_combo)
        
        # Scan button
        self.scan_button = QPushButton("Start Scan")
        self.scan_button.setIcon(QIcon("assets/start.png"))
        self.scan_button.setMinimumWidth(120)
        self.scan_button.clicked.connect(self.toggle_scan)
        url_layout.addWidget(self.scan_button)
        
        layout.addLayout(url_layout)
        
        # Options row
        options_layout = QHBoxLayout()
        
        self.follow_redirects = QCheckBox("Follow Redirects")
        self.follow_redirects.setChecked(True)
        options_layout.addWidget(self.follow_redirects)
        
        self.check_subdomains = QCheckBox("Include Subdomains")
        options_layout.addWidget(self.check_subdomains)
        
        self.use_proxy = QCheckBox("Use Proxy")
        options_layout.addWidget(self.use_proxy)
        
        self.aggressive_mode = QCheckBox("Aggressive Mode")
        options_layout.addWidget(self.aggressive_mode)
        
        options_layout.addStretch()
        
        # Threads spinner
        threads_label = QLabel("Threads:")
        threads_label.setStyleSheet("color: #ffffff;")
        options_layout.addWidget(threads_label)
        
        self.threads_spinner = QSpinBox()
        self.threads_spinner.setMinimum(1)
        self.threads_spinner.setMaximum(50)
        self.threads_spinner.setValue(10)
        options_layout.addWidget(self.threads_spinner)
        
        layout.addLayout(options_layout)
        
        group_box.setLayout(layout)
        return group_box
        
    def create_vulnerability_chart(self):
        """Create vulnerability analytics chart"""
        chart_view = QChartView()
        chart_view.setRenderHint(QPainter.Antialiasing)
        
        # Create chart
        chart = QChart()
        chart.setTitle("Vulnerability Distribution")
        chart.setAnimationOptions(QChart.SeriesAnimations)
        chart.setTheme(QChart.ChartThemeDark)
        
        # Create pie series
        series = QPieSeries()
        series.append("Critical", 0)
        series.append("High", 0)
        series.append("Medium", 0)
        series.append("Low", 0)
        series.append("Info", 0)
        
        # Customize slices
        for i, slice in enumerate(series.slices()):
            slice.setLabelVisible(True)
            slice.setLabelPosition(QPieSlice.LabelOutside)
            
            if i == 0:  # Critical - Red
                slice.setBrush(QColor("#ff4444"))
            elif i == 1:  # High - Orange
                slice.setBrush(QColor("#ff8800"))
            elif i == 2:  # Medium - Yellow
                slice.setBrush(QColor("#ffbb33"))
            elif i == 3:  # Low - Blue
                slice.setBrush(QColor("#33b5e5"))
            else:  # Info - Green
                slice.setBrush(QColor("#99cc00"))
        
        chart.addSeries(series)
        chart_view.setChart(chart)
        
        # Store reference for updates
        self.vuln_series = series
        
        return chart_view
        
    def create_log_viewer(self):
        """Create log viewer widget"""
        log_widget = QWidget()
        layout = QVBoxLayout(log_widget)
        
        # Log controls
        controls_layout = QHBoxLayout()
        
        # Log level filter
        level_label = QLabel("Log Level:")
        level_label.setStyleSheet("color: #ffffff;")
        controls_layout.addWidget(level_label)
        
        self.log_level_combo = QComboBox()
        self.log_level_combo.addItems(["All", "Debug", "Info", "Warning", "Error", "Critical"])
        self.log_level_combo.currentTextChanged.connect(self.filter_logs)
        controls_layout.addWidget(self.log_level_combo)
        
        controls_layout.addStretch()
        
        # Clear logs button
        clear_button = QPushButton("Clear Logs")
        clear_button.clicked.connect(self.clear_logs)
        controls_layout.addWidget(clear_button)
        
        # Export logs button
        export_logs_button = QPushButton("Export Logs")
        export_logs_button.clicked.connect(self.export_logs)
        controls_layout.addWidget(export_logs_button)
        
        layout.addLayout(controls_layout)
        
        # Log text area
        self.log_text = QTextEdit()
        self.log_text.setReadOnly(True)
        self.log_text.setFont(QFont("Consolas", 10))
        self.log_text.setStyleSheet("""
            QTextEdit {
                background-color: #1e1e1e;
                color: #ffffff;
                border: 1px solid #3a3a3a;
            }
        """)
        layout.addWidget(self.log_text)
        
        return log_widget
        
    def create_status_bar(self):
        """Create status bar"""
        self.status_bar = self.statusBar()
        self.status_bar.setStyleSheet("""
            QStatusBar {
                background-color: #2b2b2b;
                color: #ffffff;
                border-top: 1px solid #3a3a3a;
            }
        """)
        
        # Status label
        self.status_label = QLabel("Ready")
        self.status_bar.addWidget(self.status_label)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setMaximumWidth(200)
        self.progress_bar.setVisible(False)
        self.status_bar.addPermanentWidget(self.progress_bar)
        
        # Scan time label
        self.scan_time_label = QLabel("")
        self.status_bar.addPermanentWidget(self.scan_time_label)
        
        # Found vulnerabilities label
        self.vuln_count_label = QLabel("Vulnerabilities: 0")
        self.status_bar.addPermanentWidget(self.vuln_count_label)
        
    def setup_connections(self):
        """Setup signal connections"""
        # Connect scanner signals
        self.scanner.progress_updated.connect(self.update_progress)
        self.scanner.vulnerability_found.connect(self.add_vulnerability)
        self.scanner.scan_completed.connect(self.scan_finished)
        self.scanner.log_message.connect(self.add_log_message)
        
    def toggle_scan(self):
        """Toggle between start and stop scan"""
        if self.is_scanning:
            self.stop_scan()
        else:
            self.start_scan()
            
    def start_scan(self):
        """Start vulnerability scan"""
        url = self.url_input.text().strip()
        
        if not url:
            QMessageBox.warning(self, "Warning", "Please enter a target URL")
            return
            
        # Validate URL
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
            self.url_input.setText(url)
            
        # Update UI
        self.is_scanning = True
        self.scan_button.setText("Stop Scan")
        self.scan_button.setIcon(QIcon("assets/stop.png"))
        self.scan_action.setText("Stop Scan")
        self.scan_action.setIcon(QIcon("assets/stop.png"))
        self.progress_bar.setVisible(True)
        self.status_label.setText("Scanning...")
        
        # Clear previous results
        self.results_table.clear_results()
        self.dashboard.reset_stats()
        
        # Get scan options
        options = {
            'url': url,
            'profile': self.profile_combo.currentText().lower().replace(' ', '_'),
            'follow_redirects': self.follow_redirects.isChecked(),
            'check_subdomains': self.check_subdomains.isChecked(),
            'use_proxy': self.use_proxy.isChecked(),
            'aggressive_mode': self.aggressive_mode.isChecked(),
            'threads': self.threads_spinner.value()
        }
        
        # Log scan start
        self.add_log_message("INFO", f"Starting scan on {url}")
        self.add_log_message("INFO", f"Scan profile: {options['profile']}")
        
        # Start scan in separate thread
        self.scan_thread = threading.Thread(
            target=self.scanner.start_scan,
            args=(options,)
        )
        self.scan_thread.daemon = True
        self.scan_thread.start()
        
        # Start timer
        self.scan_start_time = datetime.now()
        self.scan_timer = QTimer()
        self.scan_timer.timeout.connect(self.update_scan_time)
        self.scan_timer.start(1000)  # Update every second
        
    def stop_scan(self):
        """Stop current scan"""
        self.scanner.stop_scan()
        self.is_scanning = False
        
        # Update UI
        self.scan_button.setText("Start Scan")
        self.scan_button.setIcon(QIcon("assets/start.png"))
        self.scan_action.setText("Start Scan")
        self.scan_action.setIcon(QIcon("assets/start.png"))
        self.progress_bar.setVisible(False)
        self.status_label.setText("Scan stopped")
        
        if hasattr(self, 'scan_timer'):
            self.scan_timer.stop()
            
        self.add_log_message("WARNING", "Scan stopped by user")
        
    def update_progress(self, value, message):
        """Update scan progress"""
        self.progress_bar.setValue(value)
        self.status_label.setText(message)
        
    def add_vulnerability(self, vulnerability):
        """Add found vulnerability to results"""
        self.results_table.add_vulnerability(vulnerability)
        self.dashboard.update_stats(vulnerability)
        
        # Update vulnerability count
        total = self.results_table.get_total_count()
        self.vuln_count_label.setText(f"Vulnerabilities: {total}")
        
        # Update chart
        self.update_vulnerability_chart()
        
        # Log vulnerability
        severity = vulnerability.get('severity', 'INFO')
        self.add_log_message(severity, f"Found: {vulnerability.get('type')} - {vulnerability.get('url', '')}")
        
    def scan_finished(self, results):
        """Handle scan completion"""
        self.is_scanning = False
        
        # Update UI
        self.scan_button.setText("Start Scan")
        self.scan_button.setIcon(QIcon("assets/start.png"))
        self.scan_action.setText("Start Scan")
        self.scan_action.setIcon(QIcon("assets/start.png"))
        self.progress_bar.setVisible(False)
        self.status_label.setText("Scan completed")
        
        if hasattr(self, 'scan_timer'):
            self.scan_timer.stop()
            
        # Show summary
        total_vulns = len(results.get('vulnerabilities', []))
        critical = len([v for v in results.get('vulnerabilities', []) if v.get('severity') == 'CRITICAL'])
        high = len([v for v in results.get('vulnerabilities', []) if v.get('severity') == 'HIGH'])
        
        self.add_log_message("INFO", f"Scan completed. Found {total_vulns} vulnerabilities")
        
        if critical > 0 or high > 0:
            QMessageBox.warning(
                self,
                "Scan Complete",
                f"Scan completed!\n\nFound {total_vulns} vulnerabilities:\n"
                f"- Critical: {critical}\n"
                f"- High: {high}\n\n"
                f"Please review the results carefully."
            )
        else:
            QMessageBox.information(
                self,
                "Scan Complete",
                f"Scan completed!\n\nFound {total_vulns} vulnerabilities.\n"
                f"No critical issues detected."
            )
            
    def update_scan_time(self):
        """Update scan duration display"""
        if hasattr(self, 'scan_start_time'):
            duration = datetime.now() - self.scan_start_time
            minutes, seconds = divmod(duration.seconds, 60)
            self.scan_time_label.setText(f"Scan Time: {minutes:02d}:{seconds:02d}")
            
    def update_vulnerability_chart(self):
        """Update vulnerability distribution chart"""
        stats = self.results_table.get_severity_stats()
        
        self.vuln_series.clear()
        
        for severity, count in stats.items():
            if count > 0:
                self.vuln_series.append(f"{severity} ({count})", count)
                
        # Re-apply colors
        for i, slice in enumerate(self.vuln_series.slices()):
            slice.setLabelVisible(True)
            
            if "CRITICAL" in slice.label():
                slice.setBrush(QColor("#ff4444"))
            elif "HIGH" in slice.label():
                slice.setBrush(QColor("#ff8800"))
            elif "MEDIUM" in slice.label():
                slice.setBrush(QColor("#ffbb33"))
            elif "LOW" in slice.label():
                slice.setBrush(QColor("#33b5e5"))
            else:
                slice.setBrush(QColor("#99cc00"))
                
    def add_log_message(self, level, message):
        """Add message to log viewer"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Color based on level
        colors = {
            "DEBUG": "#888888",
            "INFO": "#ffffff",
            "WARNING": "#ffbb33",
            "ERROR": "#ff8800",
            "CRITICAL": "#ff4444"
        }
        
        color = colors.get(level, "#ffffff")
        
        # Format message
        formatted_message = f'<span style="color: #888888">[{timestamp}]</span> '
        formatted_message += f'<span style="color: {color}">[{level}]</span> '
        formatted_message += f'<span style="color: #ffffff">{message}</span>'
        
        # Add to log
        self.log_text.append(formatted_message)
        
        # Auto-scroll to bottom
        scrollbar = self.log_text.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())
        
    def filter_logs(self, level):
        """Filter log messages by level"""
        # TODO: Implement log filtering
        pass
        
    def clear_logs(self):
        """Clear all log messages"""
        self.log_text.clear()
        
    def export_logs(self):
        """Export logs to file"""
        filename, _ = QFileDialog.getSaveFileName(
            self,
            "Export Logs",
            f"webpenetrator_logs_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            "Text Files (*.txt);;All Files (*.*)"
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(self.log_text.toPlainText())
                QMessageBox.information(self, "Success", "Logs exported successfully!")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to export logs: {str(e)}")
                
    def export_report(self):
        """Export scan report"""
        if self.results_table.get_total_count() == 0:
            QMessageBox.warning(self, "Warning", "No scan results to export")
            return
            
        # Show export dialog
        dialog = QDialog(self)
        dialog.setWindowTitle("Export Report")
        dialog.setModal(True)
        
        layout = QVBoxLayout(dialog)
        
        # Format selection
        format_group = QGroupBox("Export Format")
        format_layout = QVBoxLayout()
        
        self.pdf_radio = QRadioButton("PDF Report")
        self.pdf_radio.setChecked(True)
        format_layout.addWidget(self.pdf_radio)
        
        self.html_radio = QRadioButton("HTML Report")
        format_layout.addWidget(self.html_radio)
        
        self.json_radio = QRadioButton("JSON Data")
        format_layout.addWidget(self.json_radio)
        
        self.csv_radio = QRadioButton("CSV Table")
        format_layout.addWidget(self.csv_radio)
        
        format_group.setLayout(format_layout)
        layout.addWidget(format_group)
        
        # Options
        options_group = QGroupBox("Options")
        options_layout = QVBoxLayout()
        
        self.include_details = QCheckBox("Include vulnerability details")
        self.include_details.setChecked(True)
        options_layout.addWidget(self.include_details)
        
        self.include_remediation = QCheckBox("Include remediation advice")
        self.include_remediation.setChecked(True)
        options_layout.addWidget(self.include_remediation)
        
        self.include_screenshots = QCheckBox("Include screenshots")
        options_layout.addWidget(self.include_screenshots)
        
        options_group.setLayout(options_layout)
        layout.addWidget(options_group)
        
        # Buttons
        buttons = QDialogButtonBox(
            QDialogButtonBox.Ok | QDialogButtonBox.Cancel,
            Qt.Horizontal,
            dialog
        )
        buttons.accepted.connect(dialog.accept)
        buttons.rejected.connect(dialog.reject)
        layout.addWidget(buttons)
        
        if dialog.exec_() == QDialog.Accepted:
            # Determine format
            if self.pdf_radio.isChecked():
                format = "pdf"
                extension = "*.pdf"
            elif self.html_radio.isChecked():
                format = "html"
                extension = "*.html"
            elif self.json_radio.isChecked():
                format = "json"
                extension = "*.json"
            else:
                format = "csv"
                extension = "*.csv"
                
            # Get filename
            filename, _ = QFileDialog.getSaveFileName(
                self,
                "Export Report",
                f"webpenetrator_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{format}",
                f"{format.upper()} Files ({extension});;All Files (*.*)"
            )
            
            if filename:
                # Prepare report data
                report_data = {
                    'scan_info': {
                        'url': self.url_input.text(),
                        'date': datetime.now().isoformat(),
                        'profile': self.profile_combo.currentText()
                    },
                    'vulnerabilities': self.results_table.get_all_vulnerabilities(),
                    'statistics': self.results_table.get_severity_stats(),
                    'options': {
                        'include_details': self.include_details.isChecked(),
                        'include_remediation': self.include_remediation.isChecked(),
                        'include_screenshots': self.include_screenshots.isChecked()
                    }
                }
                
                # Generate report
                try:
                    self.report_generator.generate_report(report_data, filename, format)
                    QMessageBox.information(self, "Success", f"Report exported successfully to:\n{filename}")
                except Exception as e:
                    QMessageBox.critical(self, "Error", f"Failed to export report: {str(e)}")
                    
    def show_settings(self):
        """Show settings dialog"""
        try:
            dialog = SettingsDialog(self)
            dialog.exec_()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to open settings: {str(e)}")
            
    def show_help(self):
        """Show help dialog"""
        QMessageBox.information(self, "Help", "WebPenetrator Pro Help\n\nFor detailed documentation, please visit our website.")
        
    def import_results(self):
        """Import scan results"""
        filename, _ = QFileDialog.getOpenFileName(
            self,
            "Import Results",
            "",
            "JSON Files (*.json);;All Files (*.*)"
        )
        
        if filename:
            try:
                # TODO: Implement import functionality
                QMessageBox.information(self, "Import", "Import functionality will be implemented soon.")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to import results: {str(e)}")
                
    def set_scan_profile(self, profile):
        """Set scan profile"""
        profile_map = {
            "quick": "Quick Scan",
            "full": "Full Scan",
            "custom": "Custom Scan"
        }
        
        if profile in profile_map:
            index = self.profile_combo.findText(profile_map[profile])
            if index >= 0:
                self.profile_combo.setCurrentIndex(index)
                
    def show_crawler(self):
        """Show web crawler tool"""
        QMessageBox.information(self, "Web Crawler", "Web Crawler tool will be available in the next version.")
        
    def show_fuzzer(self):
        """Show fuzzer tool"""
        QMessageBox.information(self, "Fuzzer", "Fuzzer tool will be available in the next version.")
        
    def show_encoder(self):
        """Show encoder/decoder tool"""
        QMessageBox.information(self, "Encoder/Decoder", "Encoder/Decoder tool will be available in the next version.")
        
    def show_documentation(self):
        """Show documentation"""
        QMessageBox.information(self, "Documentation", "Please visit our website for complete documentation.")
        
    def show_about(self):
        """Show about dialog"""
        QMessageBox.about(
            self,
            "About WebPenetrator Pro",
            "WebPenetrator Pro v1.0\n\n"
            "Advanced Web Security Scanner\n\n"
            "© 2024 WebPenetrator Team\n"
            "All rights reserved."
        )
