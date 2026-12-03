"""Educational structural checks for Course 08.

These functions are the browser twin's source of truth. They do not call
CalculiX or OpenSees. A solver script lives beside this package and is
allowed to fail closed when its executable is absent.
"""

from academy_sim.snapshot import snapshot

__all__ = ["snapshot"]
