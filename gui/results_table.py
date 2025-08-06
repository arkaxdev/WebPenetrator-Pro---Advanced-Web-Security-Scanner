"""
Results Table Widget - Display scan results in a table
ویجت جدول نتایج - نمایش نتایج اسکن
"""

from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from typing import Dict, List
import json

class ResultsTable(QWidget):
    def __init__(self):
        super().__init__()
        self.vulnerabilities = []
        self.init_ui()
        
    def init_ui(self):
        """Initialize results table UI"""
        layout = QVBoxLayout(self)
        layout.setSpacing(10)
        
        # Header with filter controls
        header_layout = QHBoxLayout()
        
        # Title
        title = QLabel("Scan Results")
        title.setStyleSheet("""
            QLabel {
                font-size: 20px;
                font-weight: bold;
                color: #0d7377;
            }
        """)
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        # Filter controls
        filter_label = QLabel("Filter by Severity:")
        filter_label.setStyleSheet("color: #ffffff;")
        header_layout.addWidget(filter_label)
        
        self.severity_filter = QComboBox()
        self.severity_filter.addItems(["All", "Critical", "High", "Medium", "Low", "Info"])
        self.severity_filter.currentTextChanged.connect(self.apply_filters)
        self.severity_filter.setMinimumWidth(100)
        header_layout.addWidget(self.severity_filter)
        
        # Search box
        search_label = QLabel("Search:")
        search_label.setStyleSheet("color: #ffffff;")
        header_layout.addWidget(search_label)
        
        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Search vulnerabilities...")
        self.search_box.textChanged.connect(self.apply_filters)
        self.search_box.setMinimumWidth(200)
        header_layout.addWidget(self.search_box)
        
        layout.addLayout(header_layout)
        
        # Create table
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "Severity", "Type", "URL", "Parameter", "Method", "Description", "Actions"
        ])
        
        # Style
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #2b2b2b;
                border: 1px solid #3a3a3a;
                gridline-color: #3a3a3a;
                color: #ffffff;
            }
            QTableWidget::item {
                padding: 8px;
            }
            QTableWidget::item:selected {
                background-color: #0d7377;
            }
            QHeaderView::section {
                background-color: #1e1e1e;
                color: #ffffff;
                padding: 8px;
                border: 1px solid #3a3a3a;
                font-weight: bold;
            }
            QTableWidget::item:hover {
                background-color: #3a3a3a;
            }
        """)
        
        # Configure table
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSortingEnabled(True)
        self.table.verticalHeader().setVisible(False)
        
        # Set column widths
        self.table.setColumnWidth(0, 80)   # Severity
        self.table.setColumnWidth(1, 150)  # Type
        self.table.setColumnWidth(2, 300)  # URL
        self.table.setColumnWidth(3, 100)  # Parameter
        self.table.setColumnWidth(4, 80)   # Method
        self.table.setColumnWidth(5, 400)  # Description
        self.table.setColumnWidth(6, 100)  # Actions
        
        # Enable text wrapping
        self.table.setWordWrap(True)
        self.table.resizeRowsToContents()
        
        layout.addWidget(self.table)
        
        # Summary bar
        self.summary_label = QLabel("Total: 0 vulnerabilities")
        self.summary_label.setStyleSheet("""
            QLabel {
                color: #ffffff;
                padding: 10px;
                background-color: #1e1e1e;
                border: 1px solid #3a3a3a;
            }
        """)
        layout.addWidget(self.summary_label)
        
        # Context menu
        self.table.setContextMenuPolicy(Qt.CustomContextMenu)
        self.table.customContextMenuRequested.connect(self.show_context_menu)
        
    def add_vulnerability(self, vulnerability: Dict):
        """Add a vulnerability to the table"""
        self.vulnerabilities.append(vulnerability)
        
        row = self.table.rowCount()
        self.table.insertRow(row)
        
        # Severity
        severity = vulnerability.get('severity', 'INFO')
        severity_item = QTableWidgetItem(severity)
        severity_item.setTextAlignment(Qt.AlignCenter)
        
        # Color code severity
        colors = {
            'CRITICAL': "#ff4444",
            'HIGH': "#ff8800",
            'MEDIUM': "#ffbb33",
            'LOW': "#33b5e5",
            'INFO': "#99cc00"
        }
        
        # Create colored background
        severity_item.setBackground(QBrush(QColor(colors.get(severity, "#999999"))))
        severity_item.setForeground(QBrush(QColor("#ffffff")))
        
        # Make text bold
        font = severity_item.font()
        font.setBold(True)
        severity_item.setFont(font)
        
        self.table.setItem(row, 0, severity_item)
        
        # Type
        vuln_type = vulnerability.get('type', 'Unknown')
        type_item = QTableWidgetItem(vuln_type)
        self.table.setItem(row, 1, type_item)
        
        # URL
        url = vulnerability.get('url', '')
        url_item = QTableWidgetItem(url)
        url_item.setToolTip(url)  # Full URL in tooltip
        self.table.setItem(row, 2, url_item)
        
        # Parameter
        param = vulnerability.get('parameter', '-')
        param_item = QTableWidgetItem(param)
        self.table.setItem(row, 3, param_item)
        
        # Method
        method = vulnerability.get('method', '-')
        method_item = QTableWidgetItem(method)
        method_item.setTextAlignment(Qt.AlignCenter)
        self.table.setItem(row, 4, method_item)
        
        # Description
        desc = vulnerability.get('description', '')
        desc_item = QTableWidgetItem(desc)
        desc_item.setToolTip(desc)  # Full description in tooltip
        self.table.setItem(row, 5, desc_item)
        
        # Actions
        actions_widget = QWidget()
        actions_layout = QHBoxLayout(actions_widget)
        actions_layout.setContentsMargins(5, 0, 5, 0)
        
        # View details button
        view_btn = QPushButton("Details")
        view_btn.setMaximumWidth(60)
        view_btn.clicked.connect(lambda: self.view_details(vulnerability))
        view_btn.setStyleSheet("""
            QPushButton {
                background-color: #0d7377;
                color: white;
                border: none;
                padding: 4px 8px;
                border-radius: 3px;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #14a085;
            }
        """)
        actions_layout.addWidget(view_btn)
        
        self.table.setCellWidget(row, 6, actions_widget)
        
        # Update summary
        self.update_summary()
        
        # Auto-resize rows
        self.table.resizeRowToContents(row)
        
    def view_details(self, vulnerability: Dict):
        """Show detailed vulnerability information"""
        dialog = VulnerabilityDetailsDialog(vulnerability, self)
        dialog.exec_()
        
    def apply_filters(self):
        """Apply severity and search filters"""
        severity_filter = self.severity_filter.currentText()
        search_text = self.search_box.text().lower()
        
        for row in range(self.table.rowCount()):
            show_row = True
            
            # Check severity filter
            if severity_filter != "All":
                severity_item = self.table.item(row, 0)
                if severity_item and severity_item.text() != severity_filter.upper():
                    show_row = False
            
            # Check search filter
            if search_text and show_row:
                found = False
                for col in range(self.table.columnCount() - 1):  # Exclude actions column
                    item = self.table.item(row, col)
                    if item and search_text in item.text().lower():
                        found = True
                        break
                if not found:
                    show_row = False
            
            self.table.setRowHidden(row, not show_row)
        
        self.update_summary()
        
    def update_summary(self):
        """Update summary label"""
        visible_count = 0
        for row in range(self.table.rowCount()):
            if not self.table.isRowHidden(row):
                visible_count += 1
        
        total_count = self.table.rowCount()
        
        if visible_count == total_count:
            self.summary_label.setText(f"Total: {total_count} vulnerabilities")
        else:
            self.summary_label.setText(f"Showing: {visible_count} of {total_count} vulnerabilities")
            
    def show_context_menu(self, position):
        """Show context menu for table"""
        item = self.table.itemAt(position)
        if not item:
            return
            
        menu = QMenu(self)
        
        # Copy actions
        copy_url_action = QAction("Copy URL", self)
        copy_url_action.triggered.connect(lambda: self.copy_cell_content(item.row(), 2))
        menu.addAction(copy_url_action)
        
        copy_desc_action = QAction("Copy Description", self)
        copy_desc_action.triggered.connect(lambda: self.copy_cell_content(item.row(), 5))
        menu.addAction(copy_desc_action)
        
        menu.addSeparator()
        
        # Export actions
        export_json_action = QAction("Export as JSON", self)
        export_json_action.triggered.connect(lambda: self.export_vulnerability(item.row(), 'json'))
        menu.addAction(export_json_action)
        
        export_text_action = QAction("Export as Text", self)
        export_text_action.triggered.connect(lambda: self.export_vulnerability(item.row(), 'text'))
        menu.addAction(export_text_action)
        
        menu.exec_(self.table.mapToGlobal(position))
        
    def copy_cell_content(self, row: int, column: int):
        """Copy cell content to clipboard"""
        item = self.table.item(row, column)
        if item:
            QApplication.clipboard().setText(item.text())
            
    def export_vulnerability(self, row: int, format: str):
        """Export single vulnerability"""
        if row < len(self.vulnerabilities):
            vuln = self.vulnerabilities[row]
            
            if format == 'json':
                content = json.dumps(vuln, indent=2)
            else:  # text
                content = f"""
Vulnerability Details
====================
Type: {vuln.get('type', 'Unknown')}
Severity: {vuln.get('severity', 'Unknown')}
URL: {vuln.get('url', 'Unknown')}
Parameter: {vuln.get('parameter', 'N/A')}
Method: {vuln.get('method', 'N/A')}
Description: {vuln.get('description', 'N/A')}
Evidence: {vuln.get('evidence', 'N/A')}
Remediation: {vuln.get('remediation', 'N/A')}
"""
            
            QApplication.clipboard().setText(content)
            
    def clear_results(self):
        """Clear all results"""
        self.vulnerabilities.clear()
        self.table.setRowCount(0)
        self.update_summary()
        
    def get_all_vulnerabilities(self) -> List[Dict]:
        """Get all vulnerabilities"""
        return self.vulnerabilities
        
    def get_total_count(self) -> int:
        """Get total vulnerability count"""
        return len(self.vulnerabilities)
        
    def get_severity_stats(self) -> Dict[str, int]:
        """Get vulnerability count by severity"""
        stats = {
            'CRITICAL': 0,
            'HIGH': 0,
            'MEDIUM': 0,
            'LOW': 0,
            'INFO': 0
        }
        
        for vuln in self.vulnerabilities:
            severity = vuln.get('severity', 'INFO').upper()
            if severity in stats:
                stats[severity] += 1
                
        return stats


class VulnerabilityDetailsDialog(QDialog):
    """Dialog to show detailed vulnerability information"""
    
    def __init__(self, vulnerability: Dict, parent=None):
        super().__init__(parent)
        self.vulnerability = vulnerability
        self.init_ui()
        
    def init_ui(self):
        """Initialize dialog UI"""
        self.setWindowTitle("Vulnerability Details")
        self.setModal(True)
        self.resize(800, 600)
        
        layout = QVBoxLayout(self)
        
        # Header
        header_layout = QHBoxLayout()
        
        # Type and severity
        type_label = QLabel(self.vulnerability.get('type', 'Unknown'))
        type_label.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #0d7377;
            }
        """)
        header_layout.addWidget(type_label)
        
        header_layout.addStretch()
        
        # Severity badge
        severity = self.vulnerability.get('severity', 'INFO')
        severity_label = QLabel(severity)
        colors = {
            'CRITICAL': "#ff4444",
            'HIGH': "#ff8800",
            'MEDIUM': "#ffbb33",
            'LOW': "#33b5e5",
            'INFO': "#99cc00"
        }
        severity_label.setStyleSheet(f"""
            QLabel {{
                background-color: {colors.get(severity, '#999999')};
                color: white;
                padding: 5px 15px;
                border-radius: 15px;
                font-weight: bold;
            }}
        """)
        header_layout.addWidget(severity_label)
        
        layout.addLayout(header_layout)
        
        # Details in scrollable area
        scroll_area = QScrollArea()
        scroll_widget = QWidget()
        scroll_layout = QVBoxLayout(scroll_widget)
        
        # Add all vulnerability details
        details = [
            ("URL", self.vulnerability.get('url', 'N/A')),
            ("Parameter", self.vulnerability.get('parameter', 'N/A')),
            ("Method", self.vulnerability.get('method', 'N/A')),
            ("Description", self.vulnerability.get('description', 'N/A')),
            ("Evidence", self.vulnerability.get('evidence', 'N/A')),
            ("Payload", self.vulnerability.get('payload', 'N/A')),
            ("Remediation", self.vulnerability.get('remediation', 'N/A')),
        ]
        
        for label, value in details:
            if value and value != 'N/A':
                # Label
                label_widget = QLabel(f"{label}:")
                label_widget.setStyleSheet("""
                    QLabel {
                        font-weight: bold;
                        color: #0d7377;
                        margin-top: 10px;
                    }
                """)
                scroll_layout.addWidget(label_widget)
                
                # Value
                value_widget = QTextEdit()
                value_widget.setPlainText(str(value))
                value_widget.setReadOnly(True)
                value_widget.setMaximumHeight(100)
                value_widget.setStyleSheet("""
                    QTextEdit {
                        background-color: #2b2b2b;
                        border: 1px solid #3a3a3a;
                        color: #ffffff;
                        padding: 5px;
                    }
                """)
                scroll_layout.addWidget(value_widget)
        
        # References
        references = self.vulnerability.get('references', [])
        if references:
            ref_label = QLabel("References:")
            ref_label.setStyleSheet("""
                QLabel {
                    font-weight: bold;
                    color: #0d7377;
                    margin-top: 10px;
                }
            """)
            scroll_layout.addWidget(ref_label)
            
            for ref in references:
                ref_link = QLabel(f'<a href="{ref}" style="color: #33b5e5;">{ref}</a>')
                ref_link.setOpenExternalLinks(True)
                scroll_layout.addWidget(ref_link)
        
        scroll_layout.addStretch()
        scroll_area.setWidget(scroll_widget)
        scroll_area.setWidgetResizable(True)
        layout.addWidget(scroll_area)
        
        # Buttons
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        copy_btn = QPushButton("Copy to Clipboard")
        copy_btn.clicked.connect(self.copy_details)
        button_layout.addWidget(copy_btn)
        
        close_btn = QPushButton("Close")
        close_btn.clicked.connect(self.accept)
        close_btn.setDefault(True)
        button_layout.addWidget(close_btn)
        
        layout.addLayout(button_layout)
        
    def copy_details(self):
        """Copy vulnerability details to clipboard"""
        details = json.dumps(self.vulnerability, indent=2)
        QApplication.clipboard().setText(details)
