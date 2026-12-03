# Installation

The educational checks use the Python standard library and the course package. They do not need OpenSeesPy. A solver block runs only when that package imports. A missing import is not a displacement.

## Python

The Academy tests use Python 3.12 in continuous integration. This machine's checked scientific stack, when those imports succeed, is recorded after a real import rather than guessed.

```bash
python -m pip install -r requirements.txt
```

The lower bounds match the other Academy courses that use the same libraries:

- numpy>=2.1
- scipy>=1.14
- matplotlib>=3.9
- pytest>=8.3

Course 08 recorded OpenSeesPy 3.8.0.0 on CPython 3.12. Use that generation for the solver scripts. The import is `openseespy.opensees`. One mode still needs `eigen -fullGenLapack`.

The package import of NumPy and SciPy is not required for the analytical exercises. SciPy is used by the optional generalised eigen check in pytest. Matplotlib is used by `python/examples/figures.py`.
