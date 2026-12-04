"""Build the preserved native reference; no solver or new experiment is run."""
import subprocess
from pathlib import Path
path=Path(__file__).resolve().parents[1]/'reference/r30/src'
subprocess.run(['cc','-O3','-std=c11','-shared','-fPIC',str(path/'kernels.c'),
                '-o',str(path/'kernels.so')],check=True)
print(path/'kernels.so')
