"""
This file defines chuy as a module.
"""

# For plugins that depends on Chuy
from .core import main
from .helpers import exec_commands, list_commands

__all__ = ["exec_commands", "list_commands", "main"]

# Package Meta Data
__version__ = "1.5.0"
__authors__ = ["Eliaz Bobadilla <eliaz.bobadilladev@gmail.com>"]
__author_email__ = "eliaz.bobadilladev@gmail.com"
__url__ = "https://github.com/UltiRequiem/chuy"
__package_name__ = "chuy"
