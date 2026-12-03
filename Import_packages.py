# Pattern 1: Import the whole module
import math
# Now use: 
math.sqrt(16)

# Pattern 2: Import specific items from a module
from math import sqrt, pi
# Now use: 
sqrt(16)

#Built-in modules
# Import entire module
import random

# Use module functions
number = random.randint(1, 10)
choice = random.choice(["apple", "banana", "orange"])
print(number)
print(choice)

#common built-in modules
# Date and time
import datetime
today = datetime.date.today()
print(today)  # 2024-01-15

# Operating system
import os
current_dir = os.getcwd()
print(current_dir)

# JSON data
import json
data = {"name": "Alice", "age": 30}
json_string = json.dumps(data)

#import methods
# Import entire module
import math
result = math.sqrt(16)

# Import specific functions
from math import sqrt, pi
result = sqrt(16)
#circle_area = pi * radius ** 2

# Import with alias
import pandas as pd
df = pd.DataFrame(data)

# Import everything (avoid this!)
from math import *

#installing external packages
# Install a package
#pip install requests

# Install specific version
#pip install requests==2.28.0

# Install multiple packages
#pip install pandas numpy matplotlib

"""
Sharing your project: requirements.txt
When you share your Python project, others need to know which packages to install. 
The standard way is using a requirements.txt file:

create file with:
certifi==2024.2.2
charset-normalizer==3.3.2
idna==3.6
requests==2.31.0
urllib3==2.2.0

Installing fromrequirement.txt
pip install -r requirements.txt
"""


#After installing external packages, import and use:
# Web requests
import requests

response = requests.get("https://api.example.com/data")
data = response.json()

# Data analysis
import pandas as pd

# Create a simple DataFrame
data = {
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [25, 30, 35],
    'city': ['NYC', 'LA', 'Chicago']
}
df = pd.DataFrame(data)
print(df)