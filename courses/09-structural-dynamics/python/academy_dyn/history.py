"""CSV and plots of a three-storey OpenSees history. Values are not rebuilt from Newmark."""

import csv
from pathlib import Path


HEADER = [
    "time_s",
    "ground_acceleration_m_s2",
    "floor1_relative_displacement_m",
    "floor1_relative_velocity_m_s",
    "floor1_relative_acceleration_m_s2",
    "floor1_absolute_acceleration_m_s2",
    "floor2_relative_displacement_m",
    "floor2_relative_velocity_m_s",
    "floor2_relative_acceleration_m_s2",
    "floor2_absolute_acceleration_m_s2",
    "floor3_relative_displacement_m",
    "floor3_relative_velocity_m_s",
    "floor3_relative_acceleration_m_s2",
    "floor3_absolute_acceleration_m_s2",
]


def absolute_acceleration(history, ground):
    return [
        [relative + value for relative, value in zip(floor, ground)]
        for floor in history["relative_acceleration_m_s2"]
    ]


def write_history_csv(path, history, ground, dt):
    absolute = absolute_acceleration(history, ground)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(HEADER)
        count = len(ground)
        for index in range(count):
            row = [f"{index * dt:.8g}", f"{ground[index]:.8g}"]
            for floor in range(3):
                row.extend([
                    f"{history['relative_displacement_m'][floor][index]:.8g}",
                    f"{history['relative_velocity_m_s'][floor][index]:.8g}",
                    f"{history['relative_acceleration_m_s2'][floor][index]:.8g}",
                    f"{absolute[floor][index]:.8g}",
                ])
            writer.writerow(row)
    return path


def write_history_plots(directory, history, ground, dt, modes):
    """Four labelled figures. Matplotlib uses the Agg backend. No window is opened."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    time = [index * dt for index in range(len(ground))]
    absolute = absolute_acceleration(history, ground)
    figures = []

    def save(name, xlabel, ylabel):
        path = directory / name
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.legend()
        plt.tight_layout()
        plt.savefig(path, dpi=100)
        plt.close()
        figures.append(path)

    plt.figure()
    plt.plot(time, ground, label="ground acceleration")
    plt.title("Synthetic ground acceleration, not a recorded earthquake")
    save("ground_acceleration.png", "time (s)", "acceleration (m/s^2)")

    plt.figure()
    for floor in range(3):
        plt.plot(time, history["relative_displacement_m"][floor], label=f"floor {floor + 1} relative")
    plt.title("OpenSeesPy relative floor displacement")
    save("floor_displacement.png", "time (s)", "relative displacement (m)")

    plt.figure()
    for floor in range(3):
        plt.plot(time, absolute[floor], label=f"floor {floor + 1} absolute")
    plt.title("Absolute acceleration = relative + ground")
    save("floor_acceleration.png", "time (s)", "absolute acceleration (m/s^2)")

    plt.figure()
    levels = [1, 2, 3]
    for index, (omega, shape) in enumerate(modes, start=1):
        scale = max(abs(value) for value in shape) or 1.0
        plt.plot([0.0, *[value / scale for value in shape]], [0, *levels], marker="o", label=f"mode {index}, {omega:.3f} rad/s")
    plt.title("OpenSeesPy shear-building mode shapes, scaled to a unit peak")
    save("mode_shapes.png", "normalised amplitude", "floor")
    return figures
