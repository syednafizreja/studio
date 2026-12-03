# Environment

Python 3.11 or later runs the analytical checks with the standard library. pytest is the only third-party package the tests import.

CalculiX is optional. The tests skip the solver when `ccx` is not on PATH. Set `CCX` to an executable if the name differs. A conda build may need the DLL directory beside `ccx.exe`. The runner adds that directory, and `Library/mingw-w64/bin` when it sits next to `Library/bin`.

The local record in verification/EVIDENCE.md used CalculiX 2.23, built Mon Sep 28 09:17:36 2026. Ubuntu packages have been 2.21 in this Academy's earlier courses. Do not force every printed digit to match across those builds.

Gmsh is optional. exercises/mesh_inspect.py uses the pure-Python grid when Gmsh does not import. It does not invent a node count.

The browser does not run Python, Gmsh, or CalculiX.
