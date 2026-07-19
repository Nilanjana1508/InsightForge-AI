#!/usr/bin/env python3
import subprocess
import sys
import os

os.chdir("backend")
subprocess.run([sys.executable, "-m", "uvicorn", "app.main:app", "--port", "8000", "--reload"])
