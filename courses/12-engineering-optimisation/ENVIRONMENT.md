# Installation

Educational text CC BY 4.0.

The pages need a browser. They do not need Python.

The analytical scripts need Python 3.12, NumPy, and SciPy. The GitHub test workflow uses Python 3.12. The project script also needs pandas, Matplotlib, scikit-learn, and pymoo, as in `requirements.txt`. pymoo 0.6.1.5 publishes no Windows wheel for Python 3.15, so a 3.15 interpreter can run the classroom checks and still be unable to run the project. The versions actually imported by a successful project run are written into `project/results.json`. Do not treat a floor in `requirements.txt` as the version that produced a quoted result until that file names it.

The classroom pages do not import those packages. A missing pymoo install means the project did not run. It does not mean a front was invented.

OpenSees and CalculiX are not started by this project. The candidate check is the analytical beam. Course 08 is where a CalculiX beam deck is exercised. A missing solver number here is not a fabricated result.
