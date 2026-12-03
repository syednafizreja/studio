# Installation

The educational checks use the Python standard library and pytest. They do not need CalculiX or OpenSeesPy. A solver test skips, and says so, when the program is absent. A skip is not a result.

## Python

The Academy tests use Python 3.12 in continuous integration. On a student machine, Python 3.11 or 3.12 is the intended interpreter for OpenSeesPy.

```bash
python -m pip install -r requirements.txt
```

OpenSeesPy is optional. Install it only for the solver scripts:

```bash
python -m pip install openseespy
```

The package import is `openseespy.opensees`. If the import fails, `python/examples/cantilever_opensees.py` prints that the library is absent and does not invent a tip displacement. The checked Windows import was OpenSeesPy 3.8.0.0 on CPython 3.12. The one-degree oscillator calls `eigen -fullGenLapack` because the default ARPACK solver refused one mode on one free degree of freedom.

## CalculiX on Ubuntu

The package name is `calculix-ccx`. The executable is `/usr/bin/ccx`.

| Ubuntu release | Package version reported by packages.ubuntu.com |
| --- | --- |
| 22.04 | 2.17 |
| 24.04 | 2.21 |
| 26.04 | 2.21 |

```bash
sudo apt-get update
sudo apt-get install calculix-ccx
command -v ccx
```

The keyword names in the lessons follow Guido Dhondt, CalculiX CrunchiX User's Manual, version 2.22, as published at www.dhondt.de.

## CalculiX on Windows

The archive linked from the CalculiX discussion as the 2.22 Windows build is:

https://www.dhondt.de/calculix_2.22_4win.zip

The extracted folder contains `ccx_static.exe` and `ccx_dynamic.exe`. It does not contain a file named `ccx.exe`. Put that folder on `PATH`, or set the environment variable `CCX` to the full path of `ccx_static.exe`. This course calls `ccx_static.exe` when `ccx` is absent.

The checked Windows run used `ccx_static.exe` from that archive. The executable reported CalculiX 2.22 and a build date of Sun Aug 4 19:39:24 2024.

## CalculiX on macOS

macOS was not run for this course. No Homebrew formula is stated here. Use a build you can name, then run the same decks and keep the log.

## Viewers

CalculiX GraphiX is `cgx`. The Windows archive also contains `cgx_GLUT.exe` and `cgx_STATIC.exe`. ParaView was not installed for the checked run, and this course does not claim that ParaView reads `.frd`. `python/post/write_vtk.py` writes `samples/bar_analytical.vtk` for the analytical bar only. Its header says it is not an `.frd` conversion.

## What a run writes

`ccx` is given the job name without `.inp`, in the directory that contains the deck. The solver writes `.dat`, `.frd`, and `.sta` beside the deck. Those products are gitignored. Run the deck again to regenerate them.
