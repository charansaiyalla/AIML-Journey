import sys
from importlib import metadata

# A virtual environment isolates a project's Python interpreter and packages
# so different projects do not conflict on package versions.


# ============================================================
# 1. VIRTUAL ENVIRONMENT COMMANDS (Run in Terminal)
# ============================================================
#
# Create a virtual environment named .venv:
#   python -m venv .venv
#
# Activate on Windows (PowerShell):
#   .venv\Scripts\Activate.ps1
#
# Activate on Windows (Command Prompt):
#   .venv\Scripts\activate.bat
#
# Activate on macOS / Linux:
#   source .venv/bin/activate
#
# Deactivate the active environment:
#   deactivate


# ============================================================
# 2. PIP PACKAGE MANAGEMENT COMMANDS (Run in Terminal)
# ============================================================
#
# Install a package:
#   pip install numpy
#
# Install a specific version:
#   pip install numpy==2.2.0
#
# List installed packages:
#   pip list
#
# Show details about an installed package:
#   pip show numpy
#
# Save all installed dependencies to requirements.txt:
#   pip freeze > requirements.txt
#
# Install all packages from requirements.txt:
#   pip install -r requirements.txt
#
# Uninstall a package:
#   pip uninstall numpy


# ============================================================
# 3. INSPECTING THE CURRENT PYTHON ENVIRONMENT IN CODE
# ============================================================

# To check which Python executable is running
    # use sys.executable
print("Python executable :", sys.executable, "\n")
    # Output : Path to the active Python interpreter


# To check if the script is running inside a virtual environment
    # sys.prefix differs from sys.base_prefix inside a venv
in_venv = sys.prefix != sys.base_prefix

print("Inside virtual environment :", in_venv, "\n")
    # Output : True (when run with .venv) or False (system Python)


# To check installed package versions programmatically
    # use importlib.metadata.version()
try:
    numpy_version = metadata.version("numpy")
    print("Installed numpy version :", numpy_version, "\n")
except metadata.PackageNotFoundError:
    print("numpy is not installed in this environment", "\n")
    # Output : Installed numpy version : <version> (if installed)


# To list installed distributions in the current environment
    # use importlib.metadata.distributions()
installed = sorted({dist.metadata["Name"] for dist in metadata.distributions()})

print("Total installed packages :", len(installed))
print("Sample packages :", installed[:5], "\n")
    # Output : Count and sample list of installed packages
