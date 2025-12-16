
"""
The working directory is the folder on your computer where your Python scripts and files are located. 
When you run a Python program, it looks for files in this directory by default.

An example of a working directory is "C://file/path". 
You can set or change the working directory in several ways:
1. Using IDE Settings: Most Integrated Development Environments (IDEs) like PyCharm, VSCode, or Jupyter allow you to set the working directory in their settings or preferences.

2. Using os Module: You can change the working directory programmatically within your Python script using the os module.
import os
os.chdir("C://new/file/path")
3. Command Line: If you're running Python scripts from the command line, you can navigate to the desired directory using the cd command before executing your script.
import os
print("Current Working Directory:", os.getcwd())

This code imports the os module and prints the current working directory to the console.
"""