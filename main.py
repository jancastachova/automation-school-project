import subprocess
import sys

subprocess.run([sys.executable, "extract.py"])
print()
subprocess.run([sys.executable, "plotting.py"])

