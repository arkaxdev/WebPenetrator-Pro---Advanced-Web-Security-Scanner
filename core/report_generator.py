"""
Report Generator - Generate professional security reports
تولید گزارش‌های حرفه‌ای امنیتی
"""

import os
import json
import base64
from datetime import datetime
from typing import Dict, List, Optional
from jinja2 import Template
import pdfkit
import csv
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from io import BytesIO

class ReportGenerator:
    def __init__(self):
        self.templates = {
            'html': self._get_html_template(),
            'pdf': self._get_html_template()  # Same template, converted to PDF
        }
        
    def generate_report(self, data: Dict, output_path: str, format: str = 'html'):
        """Generate report in specified format"""
        if format == 'html':
            self._generate_html_report(data, output_path)
        elif format == 'pdf':
            self._generate_pdf_report(data, output_path)
        elif format == 'json':
            self._generate_json_report(data, output_path)
        elif format == 'csv':
            self._generate_csv_report(data, output_path)
        else:
            raise ValueError(f"Unsupported format: {format}")
    
    def _generate_html_report(self, data: Dict, output_path: str):
        """Generate HTML report"""
        template = Template(self.templates['html'])
        
        # Prepare data
        report_data = self._prepare_report_data(data)
        
        # Generate charts
        severity_chart = self._generate_severity_chart(report_data['statistics'])
        vulnerability_timeline = self._generate_timeline_chart(report_data['vulnerabilities'])
        
        # Render template
        html_content = template.render(
            **report_data,
            severity_chart=severity_chart,
            timeline_chart=vulnerability_timeline,
            generation_time=datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        )
        
        # Write to file
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
    
    def _generate_pdf_report(self, data: Dict, output_path: str):
        """Generate PDF report"""
        # First generate HTML
        html_path = output_path.replace('.pdf', '_temp.html')
        self._generate_html_report(data, html_path)
        
        # Convert to PDF
        options = {
            'page-size': 'A4',
            'margin-top': '0.75in',
            'margin-right': '0.75in',
            'margin-bottom': '0.75in',
            'margin-left': '0.75in',
            'encoding': "UTF-8",
            'no-outline': None,
            'enable-local-file-access': None
        }
        
        try:
            pdfkit.from_file(html_path, output_path, options=options)
        except Exception as e:
            # If pdfkit fails, keep the HTML version
            os.rename(html_path, output_path.replace('.pdf', '.html'))
            raise Exception(f"PDF generation failed. HTML report saved instead. Error: {str(e)}")
        finally:
            # Clean up temp file
            if os.path.exists(html_path):
                os.remove(html_path)
    
    def _generate_json_report(self, data: Dict, output_path: str):
        """Generate JSON report"""
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def _generate_csv_report(self, data: Dict, output_path: str):
        """Generate CSV report"""
        vulnerabilities = data.get('vulnerabilities', [])
        
        if not vulnerabilities:
            return
        
        # Get all unique keys
        all_keys = set()
        for vuln in vulnerabilities:
            all_keys.update(vuln.keys())
        
        # Write CSV
        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=sorted(all_keys))
            writer.writeheader()
            writer.writerows(vulnerabilities)
    
    def _prepare_report_data(self, data: Dict) -> Dict:
        """Prepare data for report generation"""
        # Sort vulnerabilities by severity
        severity_order = {'CRITICAL': 0, 'HIGH': 1, 'MEDIUM': 2, 'LOW': 3, 'INFO': 4}
        vulnerabilities = sorted(
            data.get('vulnerabilities', []),
            key=lambda x: severity_order.get(x.get('severity', 'INFO'), 5)
        )
        
        # Group vulnerabilities by type
        vuln_by_type = {}
        for vuln in vulnerabilities:
            vuln_type = vuln.get('type', 'Unknown')
            if vuln_type not in vuln_by_type:
                vuln_by_type[vuln_type] = []
            vuln_by_type[vuln_type].append(vuln)
        
        # Calculate risk score
        stats = data.get('statistics', {})
        risk_score = self._calculate_risk_score(stats)
        
        return {
            'scan_info': data.get('scan_info', {}),
            'vulnerabilities': vulnerabilities,
            'vulnerabilities_by_type': vuln_by_type,
            'statistics': stats,
            'risk_score': risk_score,
            'risk_level': self._get_risk_level(risk_score),
            'total_vulnerabilities': len(vulnerabilities),
            'unique_types': len(vuln_by_type),
            'options': data.get('options', {})
        }
    
    def _calculate_risk_score(self, stats: Dict) -> int:
        """Calculate overall risk score"""
        return (
            stats.get('critical', 0) * 10 +
            stats.get('high', 0) * 5 +
            stats.get('medium', 0) * 3 +
            stats.get('low', 0) * 1
        )
    
    def _get_risk_level(self, score: int) -> str:
        """Get risk level from score"""
        if score >= 50:
            return 'CRITICAL'
        elif score >= 30:
            return 'HIGH'
        elif score >= 15:
            return 'MEDIUM'
        elif score >= 5:
            return 'LOW'
        else:
            return 'MINIMAL'
    
    def _generate_severity_chart(self, stats: Dict) -> str:
        """Generate severity distribution chart"""
        # Create figure
        fig, ax = plt.subplots(figsize=(8, 6))
        
        # Data
        severities = ['Critical', 'High', 'Medium', 'Low', 'Info']
        counts = [
            stats.get('critical', 0),
            stats.get('high', 0),
            stats.get('medium', 0),
            stats.get('low', 0),
            stats.get('info', 0)
        ]
        colors = ['#ff4444', '#ff8800', '#ffbb33', '#33b5e5', '#99cc00']
        
        # Create bar chart
        bars = ax.bar(severities, counts, color=colors)
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            if height > 0:
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{int(height)}',
                       ha='center', va='bottom')
        
        # Styling
        ax.set_xlabel('Severity Level', fontsize=12)
        ax.set_ylabel('Number of Vulnerabilities', fontsize=12)
        ax.set_title('Vulnerability Distribution by Severity', fontsize=14, fontweight='bold')
        ax.grid(True, axis='y', alpha=0.3)
        
        # Save to base64
        buffer = BytesIO()
        plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
        buffer.seek(0)
        chart_base64 = base64.b64encode(buffer.read()).decode()
        plt.close()
        
        return f"data:image/png;base64,{chart_base64}"
    
    def _generate_timeline_chart(self, vulnerabilities: List[Dict]) -> str:
        """Generate vulnerability timeline chart"""
        # This is a placeholder - in real implementation, you'd track discovery time
        return ""
    
    def _get_html_template(self) -> str:
        """Get HTML report template"""
        return '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>WebPenetrator Security Report</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            background-color: #f5f5f5;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: white;
            box-shadow: 0 0 20px rgba(0,0,0,0.1);
        }
        
        .header {
            background: linear-gradient(135deg, #0d7377 0%, #14a085 100%);
            color: white;
            padding: 40px;
            text-align: center;
            margin: -20px -20px 30px -20px;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .header p {
            font-size: 1.2em;
            opacity: 0.9;
        }
        
        .summary-cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 40px;
        }
        
        .card {
            background: #f8f9fa;
            border-radius: 8px;
            padding: 20px;
            text-align: center;
            border: 1px solid #e9ecef;
            transition: transform 0.2s;
        }
        
        .card:hover {
            transform: translateY(-5px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }
        
        .card h3 {
            color: #495057;
            margin-bottom: 10px;
        }
        
        .card .number {
            font-size: 2.5em;
            font-weight: bold;
            color: #0d7377;
        }
        
        .risk-score {
            background: #fff3cd;
            border: 1px solid #ffeaa7;
            border-radius: 8px;
            padding: 20px;
            margin-bottom: 30px;
            text-align: center;
        }
        
        .risk-score.critical {
            background: #f8d7da;
            border-color: #f5c6cb;
        }
        
        .risk-score.high {
            background: #fff3cd;
            border-color: #ffeaa7;
        }
        
        .risk-score.medium {
            background: #cce5ff;
            border-color: #b8daff;
        }
        
        .risk-score.low {
            background: #d4edda;
            border-color: #c3e6cb;
        }
        
        .section {
            margin-bottom: 40px;
        }
        
        .section h2 {
            color: #0d7377;
            border-bottom: 2px solid #0d7377;
            padding-bottom: 10px;
            margin-bottom: 20px;
        }
        
        .vulnerability {
            background: #f8f9fa;
            border-left: 4px solid #dee2e6;
            padding: 20px;
            margin-bottom: 20px;
            border-radius: 4px;
        }
        
        .vulnerability.critical {
            border-left-color: #dc3545;
        }
        
        .vulnerability.high {
            border-left-color: #fd7e14;
        }
        
        .vulnerability.medium {
            border-left-color: #ffc107;
        }
        
        .vulnerability.low {
            border-left-color: #17a2b8;
        }
        
        .vulnerability.info {
            border-left-color: #28a745;
        }
        
        .vuln-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 10px;
        }
        
        .vuln-type {
            font-weight: bold;
            font-size: 1.1em;
        }
        
        .severity-badge {
            padding: 4px 12px;
            border-radius: 20px;
            color: white;
            font-size: 0.85em;
            font-weight: bold;
        }
        
        .severity-badge.critical {
            background-color: #dc3545;
        }
        
        .severity-badge.high {
            background-color: #fd7e14;
        }
        
        .severity-badge.medium {
            background-color: #ffc107;
            color: #333;
        }
        
        .severity-badge.low {
            background-color: #17a2b8;
        }
        
        .severity-badge.info {
            background-color: #28a745;
        }
        
        .vuln-details {
            margin-top: 15px;
        }
        
        .vuln-details p {
            margin-bottom: 8px;
        }
        
        .vuln-details strong {
            color: #495057;
        }
        
        .evidence {
            background: #e9ecef;
            padding: 10px;
            border-radius: 4px;
            font-family: monospace;
            font-size: 0.9em;
            margin-top: 10px;
            overflow-x: auto;
        }
        
        .remediation {
            background: #d4edda;
            border: 1px solid #c3e6cb;
            padding: 15px;
            border-radius: 4px;
            margin-top: 15px;
        }
        
        .chart-container {
            text-align: center;
            margin: 30px 0;
        }
        
        .chart-container img {
            max-width: 100%;
            height: auto;
        }
        
        .footer {
            text-align: center;
            padding: 20px;
            color: #6c757d;
            border-top: 1px solid #dee2e6;
            margin-top: 50px;
        }
        
        @media print {
            .container {
                box-shadow: none;
            }
            
            .vulnerability {
                page-break-inside: avoid;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>WebPenetrator Security Report</h1>
            <p>Comprehensive Vulnerability Assessment</p>
        </div>
        
        <div class="section">
            <h2>Scan Information</h2>
            <table style="width: 100%; border-collapse: collapse;">
                <tr>
                    <td style="padding: 8px; border-bottom: 1px solid #dee2e6;"><strong>Target URL:</strong></td>
                    <td style="padding: 8px; border-bottom: 1px solid #dee2e6;">{{ scan_info.target }}</td>
                </tr>
                <tr>
                    <td style="padding: 8px; border-bottom: 1px solid #dee2e6;"><strong>Scan Date:</strong></td>
                    <td style="padding: 8px; border-bottom: 1px solid #dee2e6;">{{ scan_info.start_time }}</td>
                </tr>
                <tr>
                    <td style="padding: 8px; border-bottom: 1px solid #dee2e6;"><strong>Scan Profile:</strong></td>
                    <td style="padding: 8px; border-bottom: 1px solid #dee2e6;">{{ scan_info.profile }}</td>
                </tr>
                <tr>
                    <td style="padding: 8px; border-bottom: 1px solid #dee2e6;"><strong>Duration:</strong></td>
                    <td style="padding: 8px; border-bottom: 1px solid #dee2e6;">{{ scan_info.duration }}</td>
                </tr>
            </table>
        </div>
        
        <div class="summary-cards">
            <div class="card">
                <h3>Total Vulnerabilities</h3>
                <div class="number">{{ total_vulnerabilities }}</div>
            </div>
            <div class="card">
                <h3>Critical</h3>
                <div class="number" style="color: #dc3545;">{{ statistics.critical }}</div>
            </div>
            <div class="card">
                <h3>High</h3>
                <div class="number" style="color: #fd7e14;">{{ statistics.high }}</div>
            </div>
            <div class="card">
                <h3>Medium</h3>
                <div class="number" style="color: #ffc107;">{{ statistics.medium }}</div>
            </div>
        </div>
        
        <div class="risk-score {{ risk_level|lower }}">
            <h3>Overall Risk Assessment</h3>
            <div style="font-size: 2em; font-weight: bold; margin: 10px 0;">{{ risk_level }}</div>
            <p>Risk Score: {{ risk_score }}/100</p>
        </div>
        
        {% if severity_chart %}
        <div class="chart-container">
            <h2>Vulnerability Distribution</h2>
            <img src="{{ severity_chart }}" alt="Severity Distribution Chart">
        </div>
        {% endif %}
        
        <div class="section">
            <h2>Detailed Findings</h2>
            
            {% for vuln_type, vulns in vulnerabilities_by_type.items() %}
            <h3 style="margin-top: 30px; color: #495057;">{{ vuln_type }}</h3>
            
            {% for vuln in vulns %}
            <div class="vulnerability {{ vuln.severity|lower }}">
                <div class="vuln-header">
                    <span class="vuln-type">{{ vuln.subtype|default(vuln.type) }}</span>
                    <span class="severity-badge {{ vuln.severity|lower }}">{{ vuln.severity }}</span>
                </div>
                
                <div class="vuln-details">
                    <p><strong>URL:</strong> {{ vuln.url }}</p>
                    {% if vuln.parameter %}
                    <p><strong>Parameter:</strong> {{ vuln.parameter }}</p>
                    {% endif %}
                    {% if vuln.method %}
                    <p><strong>Method:</strong> {{ vuln.method }}</p>
                    {% endif %}
                    
                    <p><strong>Description:</strong> {{ vuln.description }}</p>
                    
                    {% if vuln.evidence %}
                    <div class="evidence">
                        <strong>Evidence:</strong><br>
                        {{ vuln.evidence }}
                    </div>
                    {% endif %}
                    
                    {% if vuln.payload %}
                    <div class="evidence">
                        <strong>Payload:</strong><br>
                        {{ vuln.payload }}
                    </div>
                    {% endif %}
                    
                    {% if options.include_remediation and vuln.remediation %}
                    <div class="remediation">
                        <strong>Remediation:</strong><br>
                        {{ vuln.remediation }}
                    </div>
                    {% endif %}
                </div>
            </div>
            {% endfor %}
            {% endfor %}
        </div>
        
        <div class="footer">
            <p>Generated by WebPenetrator Pro on {{ generation_time }}</p>
            <p>This report contains confidential security information and should be handled accordingly.</p>
        </div>
    </div>
</body>
</html>
'''
