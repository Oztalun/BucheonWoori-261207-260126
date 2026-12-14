import pyfiglet
from termcolor import colored

py_text = pyfiglet.figlet_format("!@#$%^&*()_-=+|\\`~,<.>/?;:\'\"{}[]123456789")
color_text = colored(py_text, "yellow", "on_blue",["bold"])
print(color_text)