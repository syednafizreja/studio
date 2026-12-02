# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Show that this Python can run a file. The standard library is enough."""

import sys

print("Python", sys.version.split()[0])
print("executable", sys.executable)
print("This file uses the standard library only.")
print("25 kN =", 25 * 1000, "N")
print("A script is this file. The interpreter is the python command that started it.")
