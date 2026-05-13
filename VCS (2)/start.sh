#!/bin/bash

# VCS Website Local Server Launcher
# Simple script to start the local development server

echo "=========================================="
echo "  VC SOLUTIONS GROUP - LOCAL SERVER"
echo "=========================================="
echo ""
echo "Starting server on port 8000..."
echo ""
echo "Available pages:"
echo "  • Landing:     http://localhost:8000/landing.html"
echo "  • Home:        http://localhost:8000/index.html"
echo "  • About:       http://localhost:8000/about.html"
echo "  • Services:    http://localhost:8000/services.html"
echo "  • Projects:    http://localhost:8000/projects.html"
echo "  • Methodology: http://localhost:8000/methodology.html"
echo ""
echo "Press Ctrl+C to stop the server"
echo "=========================================="
echo ""

# Open the landing page in default browser
open "http://localhost:8000/landing.html" 2>/dev/null || xdg-open "http://localhost:8000/landing.html" 2>/dev/null

# Start Python's built-in HTTP server
python3 -m http.server 8000
