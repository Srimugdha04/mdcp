"""
PythonAnywhere WSGI Configuration
----------------------------------
In PythonAnywhere Dashboard:
  - Source code:   /home/YOUR_USERNAME/srimu
  - Working dir:   /home/YOUR_USERNAME/srimu
  - WSGI file:     point to this file OR use the auto-generated one
  - Python version: 3.10
"""

import sys
import os

# Add your project folder to the path
project_home = os.path.dirname(os.path.abspath(__file__))
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Import the Flask app
from app import app as application  # noqa
