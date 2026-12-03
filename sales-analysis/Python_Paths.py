#Python Paths
#Understanding how Python finds files
"""
Going down into subfolders: Use / for files, . for imports
Going up to parent folders: Use ../ for files, add to sys.path for imports
Same folder: Just use the filename
"""


""" 
# From script.py, accessing different locations:
"data/sales.csv"        # Down into data folder
"../config.json"        # Up one level
"helper.py"             # Same folder

# For imports:
import helper           # Same folder - no path needed!
import data.processor   # Down into data folder

# Parent folder imports need sys.path:
import sys
sys.path.append("..")   # Add parent to path
import parent_module    # Now you can import

"""

"""
The simple rule
When Python runs, it has a “current working directory” - the folder it’s currently in. 
All file paths start from there.

import os

# See where Python is right now
print(os.getcwd())
"""

"""
Let’s say you have this structure:
my-project/
├── script.py
├── data.txt
└── folder/
    └── other.txt

    
If you run script.py:

# Python can find these:
open("data.txt")           # Same folder
open("folder/other.txt")   # Subfolder

# Python CAN'T find these (they don't exist from here):
open("other.txt")          # Wrong! It's in a subfolder
open("../parent.txt")      # Looking in parent folder
"""

"""
Files vs modules - key difference
Python handles regular files and Python modules differently: Regular files (CSV, TXT, JSON):

    Use open() or file-reading functions
    Need the exact path from your current directory
    Use forward slashes: data/sales.csv

# Reading a CSV file - needs exact path
with open("data/sales.csv", "r") as file:
    content = file.read()
"""


"""
Python modules (importing code):

    Use import statements
    Python searches in multiple locations (sys.path)
    Use dots instead of slashes: folder.module

# Importing a module - Python searches for it
import mymodule                    # Looks for mymodule.py
from folder.utils import helper    # Looks for folder/utils.py

"""

"""
How Python finds modules
Python looks for modules (other .py files) in specific places. You can see these places:

import sys
print(sys.path)  # List of folders Python checks

The list includes:

    The folder containing your script
    Python’s built-in library folders
    Installed packages

"""

"""
Adding your own folders
Sometimes you need Python to look in additional places:

import sys

# Add a folder to Python's search path
sys.path.append("/path/to/my/folder")

# Now you can import from that folder
import mymodule

Common example - importing from a parent folder:
import sys
import os

# Go up one level from current script
parent = os.path.dirname(os.path.dirname(__file__))
sys.path.append(parent)

"""