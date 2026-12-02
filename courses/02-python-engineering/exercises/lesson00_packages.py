# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Report whether the course packages import. Missing is a message, not a fake result."""

import importlib

NEEDED = ("numpy", "scipy", "matplotlib", "pandas", "pytest")

for name in NEEDED:
    try:
        module = importlib.import_module(name)
    except ImportError:
        print(f"{name}: missing")
        continue
    print(f"{name}: {getattr(module, '__version__', 'imported')}")
