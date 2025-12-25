#!/usr/bin/env python3
"""
Streamlit App Runner

Standalone script to run the Streamlit web application with proper imports.
"""

import sys
from pathlib import Path

# Add the src directory to Python path
src_path = Path(__file__).parent.parent.parent
sys.path.insert(0, str(src_path))

# Import and run the app
from aceinthehole.web.app import main

if __name__ == "__main__":
    main()