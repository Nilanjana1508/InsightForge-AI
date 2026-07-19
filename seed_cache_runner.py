#!/usr/bin/env python3
import sys
import os
os.chdir('backend')
sys.path.insert(0, '.')
from app.services.seed_cache import seed_cache
seed_cache()
