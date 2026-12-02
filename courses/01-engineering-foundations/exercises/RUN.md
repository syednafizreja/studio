# Run the Python files on your computer

Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The Python files are MIT.

The Academy website calculates the vector laboratory in JavaScript. It does not run Python. These files run where you install Python.

## Install

Install Python 3.12 or newer from [python.org](https://www.python.org/downloads/). On Windows, enable the installer option that adds Python to PATH. Close and reopen the terminal after installing.

In a terminal:

```bash
python --version
```

You want a version number of 3.12 or higher. If the command is not found, the installer did not put Python on PATH.

VS Code is a convenient editor. Install it from the VS Code site if you want it. Any editor that saves a plain `.py` file is enough. From the editor's terminal, or from PowerShell, the run command is the same.

## Where to stand

Open a terminal in `courses/01-engineering-foundations`. On Windows PowerShell, if the course is in the Studio repository:

```powershell
Set-Location courses\01-engineering-foundations
python exercises\lesson05_weight_and_components.py
```

From the repository root the same file is:

```powershell
python courses\01-engineering-foundations\exercises\lesson05_weight_and_components.py
```

## Files

| File | What it is |
| --- | --- |
| `exercises/lesson05_weight_and_components.py` | The program from lesson 05. It should run as it stands. |
| `exercises/lesson06_cable_joint.py` | A starter. It prints the load and the angles, then stops before the tensions. |
| `exercises/lesson07_degrees_bug.py` | Wrong on purpose. It passes degrees to cosine. |
| `exercises/lesson08_mini_project.py` | The mini-project starter. |
| `exercises/practice.py` | Short tasks. Each one tells you it is not calculated yet. |
| `solutions/` | The same tasks finished, with the equilibrium residual printed. Open this after your own attempt. |
| `python/foundations.py` | The equations, in the same form as `js/foundations.js`. |
| `notebooks/cable_joint_equilibrium.ipynb` | The worked joint in Jupyter. Jupyter is optional. |

## Jupyter, if you want it

Jupyter is not required. If you have it:

```powershell
Set-Location courses\01-engineering-foundations
python -m jupyter notebook notebooks\cable_joint_equilibrium.ipynb
```

If that command fails, run `solutions/lesson06_cable_joint.py` instead. It is the same worked joint.

The notebook looks for `python/foundations.py` when the working directory is the course folder or the `notebooks` folder. Start Jupyter from one of those two folders.
