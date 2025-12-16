# %% What is a Library?
"""
A library (or module) is a collection of pre-written code
that you can use in your programs.

Why use libraries?
- Don't reinvent the wheel
- Tested and reliable code
- Save time and effort
"""

# %% Basic Import
# Import the entire library
import random

# Use it with library_name.function()
number = random.randint(1, 100)
print(f"Random number: {number}")

# %% Import Specific Items
# Import only what you need
from datetime import datetime

# Use directly without prefix
now = datetime.now()
print(f"Current time: {now}")

# %% Import with Alias - Give a library a shorter name
import datetime as dt

today = dt.date.today()
print(f"Today: {today}")

# %% What is a Library?
"""
A library (or module) is a collection of pre-written code
that you can use in your programs.

Why use libraries?
- Don't reinvent the wheel
- Tested and reliable code
- Save time and effort
"""

# %% Basic Import
# Import the entire library
import random

# Use it with library_name.function()
number = random.randint(1, 100)
print(f"Random number: {number}")

# %% Import Specific Items
# Import only what you need
from datetime import datetime

# Use directly without prefix
now = datetime.now()
print(f"Current time: {now}")

# %% Import with Alias - Give a library a shorter name
import datetime as dt

today = dt.date.today()
print(f"Today: {today}")

# %% Common Built-in Libraries
"""
Python comes with many useful libraries:

| Library    | Purpose                          |
|------------|----------------------------------|
| os         | Operating system, file paths     |
| json       | Read/write JSON data             |
| datetime   | Dates and times                  |
| random     | Random numbers                   |
| math       | Mathematical functions           |
"""

# %% Installing External Libraries
"""
External libraries need to be installed first:

pip install azure-ai-projects
pip install azure-identity

Then import like normal:
from azure.ai.projects import AIProjectClient
"""