"""Write two teaching figures. The Academy page does not run this file."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "python"))
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from academy_dyn.sdof import natural_period, undamped_free

root = Path(__file__).resolve().parents[2]
out = root / "samples"
out.mkdir(exist_ok=True)
period = natural_period()
times = [period * index / 200 for index in range(201)]
values = [undamped_free(time) for time in times]
figure, axis = plt.subplots(figsize=(6, 3))
axis.plot(times, values, color="#22d3ee")
axis.set_xlabel("time (s)")
axis.set_ylabel("displacement (m)")
axis.set_title("Undamped free vibration, analytical")
figure.tight_layout()
figure.savefig(out / "free_vibration.png", dpi=120)
plt.close(figure)
print(out / "free_vibration.png")
