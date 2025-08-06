"""
Scanner Engine - Core vulnerability scanning logic
موتور اصلی اسکن آسیب‌پذیری‌ها
"""

import asyncio
import aiohttp
import re
import json
import time
import urllib.parse
from datetime import datetime
from typing import Dict, List, Optional, Tuple
from concurrent.futures import ThreadPoolExecutor
from PyQt5.QtCore import QObject, pyqtSignal
import ssl
import certifi

# Import vulnerability modules
from modules.xss_scanner import XSSScanner
from modules.sqli_scanner import SQLiScanner
from modules.csrf_scanner import CSRFScanner
from modules.lfi_scanner import LFIScanner

class ScannerEngine(QObject):
    # Signals
    progress_updated = pyqtSignal(int, str)  # progress, message
    vulnerability_found = pyqtSignal(dict)   # vulnerability data
    scan_completed = pyqtSignal(dict)        # scan results
    log_message = pyqtSignal(str, str)       # level, message
    
    def __init__(self):
        super().__init__()
        self.is_running = False
        self.session = None
        self.results = {
            'vulnerabilities': [],
            'scan_info': {},
            'statistics': {}
        }
        
        # Initialize scanners
        self.scanners = {
            'xss': XSSScanner(),
            'sqli': SQLiScanner(),
            'csrf': CSRFScanner(),
            'lfi': LFIScanner()
        }
        
    def start_scan(self, options: Dict):
        """Start vulnerability scan with given options"""
        self.is_running = True
        self.results = {
            'vulnerabilities': [],
            'scan_info': {
                'target': options['url'],
                'start_time': datetime.now().isoformat(),
                'profile': options.get('profile', 'full_scan'),
                'options': options
            },
            'statistics': {
                'total': 0,
                'critical': 0,
                'high': 0,
                'medium': 0,
                'low': 0,
                'info': 0
            }
        }
        
        # Run async scan
        asyncio.run(self._async_scan(options))
        
    async def _async_scan(self, options: Dict):
        """Asynchronous scan implementation"""
        try:
            # Create session
            ssl_context = ssl.create_default_context(cafile=certifi.where())
            ssl_context.check_hostname = False
            ssl_context.verify_mode = ssl.CERT_NONE
            
            connector = aiohttp.TCPConnector(ssl=ssl_context, limit=options.get('threads', 10))
            timeout = aiohttp.ClientTimeout(total=30)
            
            self.session = aiohttp.ClientSession(
                connector=connector,
                timeout=timeout,
                headers={
                    'User-Agent': 'WebPenetrator/1.0 (Security Scanner)',
                    'Accept': '*/*',
                    'Accept-Language': 'en-US,en;q=0.9',
                    'Accept-Encoding': 'gzip, deflate'
                }
            )
            
            target_url = options['url']
            
            # Phase 1: Information Gathering (10%)
            self.log_message.emit("INFO", "Phase 1: Information Gathering")
            self.progress_updated.emit(5, "Gathering target information...")
            
            # Check if target is alive
            if not await self._check_target_alive(target_url):
                self.log_message.emit("ERROR", f"Target {target_url} is not accessible")
                return
            
            # Skip subdomain enumeration and port scanning (modules not available)
            self.progress_updated.emit(10, "Skipping port scanning...")
            
            # Phase 2: Simplified crawling (20%)
            self.log_message.emit("INFO", "Phase 2: Simplified URL Discovery")
            self.progress_updated.emit(15, "Discovering URLs...")
            
            # Simple URL discovery (crawler module not available)
            urls = [target_url]  # Just test the main URL
            forms = []  # No form discovery without crawler
            
            self.log_message.emit("INFO", f"Testing {len(urls)} URLs")
            self.progress_updated.emit(20, f"Found {len(urls)} endpoints to test")
            
            # Phase 3: Vulnerability Scanning (70%)
            self.log_message.emit("INFO", "Phase 3: Vulnerability Scanning")
            
            # Determine which scanners to run based on profile
            active_scanners = self._get_active_scanners(options.get('profile', 'full_scan'))
            
            total_tests = len(urls) * len(active_scanners)
            completed_tests = 0
            
            # Skip header and CORS scans (modules not available)
            self.progress_updated.emit(30, "Starting vulnerability scans...")
            
            # Scan each URL with active scanners
            for i, url in enumerate(urls):
                if not self.is_running:
                    break
                    
                for scanner_name in active_scanners:
                    if not self.is_running:
                        break
                        
                    scanner = self.scanners[scanner_name]
                    
                    # Update progress
                    completed_tests += 1
                    progress = 30 + int((completed_tests / total_tests) * 60)
                    self.progress_updated.emit(
                        progress,
                        f"Testing {scanner_name.upper()} on {self._truncate_url(url)}"
                    )
                    
                    try:
                        # Run scanner
                        vulnerabilities = await scanner.scan(url, self.session, forms)
                        
                        # Add found vulnerabilities
                        for vuln in vulnerabilities:
                            self._add_vulnerability(vuln)
                            
                    except Exception as e:
                        self.log_message.emit("ERROR", f"Error in {scanner_name} scanner: {str(e)}")
            
            # Skip authentication testing (module not available)
            
            # Phase 5: Report Generation (10%)
            self.log_message.emit("INFO", "Phase 4: Finalizing Results")
            self.progress_updated.emit(95, "Generating report...")
            
            # Calculate statistics
            self._calculate_statistics()
            
            # Add scan completion info
            self.results['scan_info']['end_time'] = datetime.now().isoformat()
            self.results['scan_info']['duration'] = self._calculate_duration()
            
            self.progress_updated.emit(100, "Scan completed")
            
        except Exception as e:
            self.log_message.emit("ERROR", f"Scan error: {str(e)}")
            
        finally:
            if self.session:
                await self.session.close()
            
            self.is_running = False
            self.scan_completed.emit(self.results)
    
    async def _check_target_alive(self, url: str) -> bool:
        """Check if target is accessible"""
        try:
            async with self.session.get(url) as response:
                return response.status < 500
        except:
            return False
    
    def _get_active_scanners(self, profile: str) -> List[str]:
        """Get list of active scanners based on profile"""
        if profile == 'quick_scan':
            return ['xss', 'sqli']
        elif profile == 'full_scan':
            return list(self.scanners.keys())
        else:  # custom
            # TODO: Allow user to select specific scanners
            return ['xss', 'sqli', 'csrf', 'lfi']
    
    def _add_vulnerability(self, vulnerability: Dict):
        """Add vulnerability to results"""
        # Add timestamp
        vulnerability['timestamp'] = datetime.now().isoformat()
        
        # Add to results
        self.results['vulnerabilities'].append(vulnerability)
        
        # Update statistics
        severity = vulnerability.get('severity', 'INFO').upper()
        self.results['statistics']['total'] += 1
        self.results['statistics'][severity.lower()] = \
            self.results['statistics'].get(severity.lower(), 0) + 1
        
        # Emit signal
        self.vulnerability_found.emit(vulnerability)
        
        # Log
        self.log_message.emit(
            severity,
            f"Found {vulnerability.get('type', 'Unknown')} vulnerability at {vulnerability.get('url', 'Unknown')}"
        )
    
    def _truncate_url(self, url: str, max_length: int = 50) -> str:
        """Truncate URL for display"""
        if len(url) <= max_length:
            return url
        return url[:max_length-3] + "..."
    
    def _calculate_statistics(self):
        """Calculate final statistics"""
        stats = self.results['statistics']
        
        # Risk score calculation
        risk_score = (
            stats.get('critical', 0) * 10 +
            stats.get('high', 0) * 5 +
            stats.get('medium', 0) * 3 +
            stats.get('low', 0) * 1
        )
        
        stats['risk_score'] = risk_score
        
        # Risk level
        if risk_score >= 50:
            stats['risk_level'] = 'CRITICAL'
        elif risk_score >= 30:
            stats['risk_level'] = 'HIGH'
        elif risk_score >= 15:
            stats['risk_level'] = 'MEDIUM'
        elif risk_score >= 5:
            stats['risk_level'] = 'LOW'
        else:
            stats['risk_level'] = 'MINIMAL'
    
    def _calculate_duration(self) -> str:
        """Calculate scan duration"""
        start = datetime.fromisoformat(self.results['scan_info']['start_time'])
        end = datetime.fromisoformat(self.results['scan_info']['end_time'])
        duration = end - start
        
        hours, remainder = divmod(duration.seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        
        if hours > 0:
            return f"{hours}h {minutes}m {seconds}s"
        elif minutes > 0:
            return f"{minutes}m {seconds}s"
        else:
            return f"{seconds}s"
    
    def stop_scan(self):
        """Stop current scan"""
        self.is_running = False
        self.log_message.emit("WARNING", "Scan stop requested")
