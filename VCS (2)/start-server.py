#!/usr/bin/env python3
"""
Simple HTTP Server for VCS Website
Run this script to view the website locally
"""

import http.server
import socketserver
import webbrowser
import os
from pathlib import Path

# Configuration
PORT = 8000
DIRECTORY = Path(__file__).parent

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DIRECTORY), **kwargs)
    
    def end_headers(self):
        # Add CORS headers for local development
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        super().end_headers()

def main():
    os.chdir(DIRECTORY)
    
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        url = f"http://localhost:{PORT}/landing.html"
        print("=" * 60)
        print("  VC SOLUTIONS GROUP - LOCAL SERVER")
        print("=" * 60)
        print(f"\n  🌐 Server running at: http://localhost:{PORT}")
        print(f"  📄 Landing page: {url}")
        print(f"\n  Available pages:")
        print(f"     • Landing Page:  /landing.html")
        print(f"     • Home:          /index.html")
        print(f"     • About:         /about.html")
        print(f"     • Services:      /services.html")
        print(f"     • Projects:      /projects.html")
        print(f"     • Methodology:   /methodology.html")
        print(f"\n  Press Ctrl+C to stop the server")
        print("=" * 60)
        
        # Open browser automatically
        print(f"\n  Opening browser...")
        webbrowser.open(url)
        
        # Start serving
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n  Server stopped.")
            print("=" * 60)

if __name__ == "__main__":
    main()
