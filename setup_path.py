import sys
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

# Add the project root to the Python path
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

print(">>> PATH FIXED")
print(">>> ROOT:", ROOT)
print(">>> sys.path:", sys.path)
