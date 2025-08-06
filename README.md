WebPenetrator Pro - Advanced Web Security Scanner
Professional Web Penetration Testing Tool with a Graphical User Interface




WebPenetrator Pro is an advanced web penetration testing tool with a user-friendly graphical interface, designed to identify security vulnerabilities in websites.

🚀 Features
Vulnerability Scanners
XSS Scanner: Identifies Cross-Site Scripting vulnerabilities (Reflected, Stored, DOM-based)

SQL Injection Scanner: Tests for various SQL Injection types (Error-based, Blind, Time-based)

CSRF Scanner: Detects Cross-Site Request Forgery vulnerabilities

LFI/RFI Scanner: Tests for Local/Remote File Inclusion vulnerabilities

SSRF Scanner: Identifies Server-Side Request Forgery vulnerabilities

XXE Scanner: Tests for XML External Entity Injection vulnerabilities

Command Injection Scanner: Detects Command Injection vulnerabilities

File Upload Scanner: Identifies File Upload vulnerabilities

Authentication Scanner: Tests authentication mechanisms

CORS Scanner: Verifies CORS configurations

Security Headers Scanner: Inspects security headers

Additional Tools
Web Crawler: Automated website crawling

Port Scanner: Scans for open ports

Subdomain Scanner: Discovers subdomains

Fuzzer: Random input fuzz testing

Encoder/Decoder: Encoding and decoding tools

Graphical User Interface
Modern design with PyQt5

Professional dark theme

Interactive dashboard

Real-time result display

Statistical charts

Reporting
Professional HTML reports

PDF export

JSON and CSV export

Statistical charts

Vulnerability remediation recommendations

📋 Prerequisites
Python 3.8 or higher

Windows/Linux/macOS

wkhtmltopdf (for PDF report generation)

🔧 Installation
1. Clone the Project
bash
Copy
Edit
git clone https://github.com/arkaxdev/WebPenetrator-Pro---Advanced-Web-Security-Scanner.git
cd webpenetrator-pro
2. Create a Virtual Environment
bash
Copy
Edit
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
3. Install Dependencies
bash
Copy
Edit
pip install -r requirements.txt
4. Install wkhtmltopdf (For PDF Reporting)
Windows: Download from wkhtmltopdf.org

Linux: sudo apt-get install wkhtmltopdf

macOS: brew install wkhtmltopdf

🚀 Running the Tool
bash
Copy
Edit
python main.py
📖 User Guide
1. Starting a Scan
Enter the target URL

Select a scan profile:

Quick Scan: Fast scan (XSS, SQLi, Headers)

Full Scan: Complete scan (all modules)

Custom Scan: Manually select modules

Optional settings:

Follow Redirects

Include Subdomains

Use Proxy

Aggressive Mode

Number of Threads

Click the "Start Scan" button

2. Viewing Results
Dashboard: Overview of vulnerabilities

Scan Results: Detailed information on each vulnerability

Analytics: Statistical charts

Logs: Detailed scan logs

3. Generating Reports
Navigate to File > Export Report

Choose a format (PDF, HTML, JSON, CSV)

Select report options

Save the file

⚙️ Advanced Settings
Using a Proxy
python
Copy
Edit
# Enable Proxy in the settings
# Enter the proxy address: http://127.0.0.1:8080
Customizing Payloads
Edit the module files located in modules/:

python
Copy
Edit
# modules/xss_scanner.py
self.payloads = [
    # Add a new payload
    '<script>alert(document.domain)</script>',
    # ...
]
🔒 Security Considerations
⚠️ Warning: This tool should only be used for authorized security testing!

Always obtain written permission before performing testing

Do not use this tool against unauthorized systems

Users are responsible for any misuse

🐛 Troubleshooting
Module Import Errors
bash
Copy
Edit
pip install --upgrade -r requirements.txt
PDF Generation Errors
Ensure wkhtmltopdf is installed

Add the wkhtmltopdf path to your system’s PATH

GUI Execution Issues
bash
Copy
Edit
# Reinstall PyQt5
pip uninstall PyQt5 PyQt5-Qt5 PyQt5-sip
pip install PyQt5
📊 Project Structure
bash
Copy
Edit
webpenetrator-pro/
├── main.py                 # Main entry point
├── requirements.txt        # Dependencies
├── README.md               # Documentation
├── core/                   # Core modules
│   ├── scanner_engine.py   # Scanner engine
│   └── report_generator.py # Report generator
├── gui/                    # GUI components
│   ├── main_window.py      # Main window
│   ├── dashboard_widget.py # Dashboard widget
│   └── ...
├── modules/                # Scan modules
│   ├── xss_scanner.py
│   ├── sqli_scanner.py
│   └── ...
└── assets/                 # Images and icons
🤝 Contributing
Your contributions to improving this project are highly valued:

Fork the project

Create a new branch (git checkout -b feature/amazing-feature)

Commit your changes (git commit -m 'Add amazing feature')

Push the branch (git push origin feature/amazing-feature)

Create a Pull Request

📝 License
This project is developed for educational and research purposes.

👥 Development Team
Lead Developer: CyberSec Research Lab

Security Researchers: Anonymous Contributors

📞 Contact
Email: security@example.com

Telegram: @websecuritylab

Note: Using this tool on unauthorized systems is illegal and may result in legal consequences.