# QA First Artifact (No HTTP)

This repo is a minimal QA automation artifact demonstrating:
- pytest unit tests
- edge cases + negative tests
- deterministic, reproducible runs

## Setup (Windows PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install pytest
# Check import search path for this repo only #
python -c "import sys, sut; print(sut.__file__); print([p for p in sys.path if 'site-packages' in p])"
# check your machine's sys.path entries
python -c "import sys; print('CWD:', __import__('os').getcwd()); print('---'); print('\n'.join(sys.path))"
#immediately check before pytest if import src/ will work
python -c "import importlib; importlib.import_module('src'); print('src import OK')"