"""Synthetic acceleration. This module does not read a strong-motion archive."""

import hashlib
import math

from academy_dyn.constants import (
    G_M_PER_S2,
    PULSE_A_M_PER_S2,
    PULSE_S,
    SYNTHETIC_CENTRE_S,
    SYNTHETIC_DT_S,
    SYNTHETIC_DURATION_S,
    SYNTHETIC_PERIOD_S,
    SYNTHETIC_PGA_M_PER_S2,
    SYNTHETIC_SIGMA_S,
)


def half_sine(time, amplitude=PULSE_A_M_PER_S2, duration=PULSE_S):
    if time < 0.0 or time > duration:
        return 0.0
    return amplitude * math.sin(math.pi * time / duration)


def _raw_modulated(time):
    envelope = math.exp(-0.5 * ((time - SYNTHETIC_CENTRE_S) / SYNTHETIC_SIGMA_S) ** 2)
    return math.sin(2.0 * math.pi * time / SYNTHETIC_PERIOD_S) * envelope


def synthetic_series(dt=SYNTHETIC_DT_S, duration=SYNTHETIC_DURATION_S, pga=SYNTHETIC_PGA_M_PER_S2):
    count = int(round(duration / dt)) + 1
    times = [index * dt for index in range(count)]
    raw = [_raw_modulated(time) for time in times]
    mean = sum(raw) / len(raw)
    centred = [value - mean for value in raw]
    peak = max(abs(value) for value in centred)
    if peak == 0.0:
        raise RuntimeError("The synthetic series has no peak.")
    scale = pga / peak
    acceleration = [value * scale for value in centred]
    return {
        "time_s": times,
        "acceleration_m_per_s2": acceleration,
        "dt_s": dt,
        "duration_s": times[-1],
        "samples": count,
        "pga_m_per_s2": max(abs(value) for value in acceleration),
        "mean_m_per_s2": sum(acceleration) / len(acceleration),
        "scale_after_mean_removal": scale,
        "kind": "synthetic",
    }


def cumulative_squared(series):
    values = series["acceleration_m_per_s2"]
    dt = series["dt_s"]
    total = 0.0
    for left, right in zip(values, values[1:]):
        total += 0.5 * (left * left + right * right) * dt
    return total


def arias_intensity(series, gravity=G_M_PER_S2):
    """Arias intensity from the integral of squared acceleration. g is stated beside the call."""
    return math.pi / (2.0 * gravity) * cumulative_squared(series)


def significant_duration(series, start=0.05, stop=0.95):
    values = series["acceleration_m_per_s2"]
    dt = series["dt_s"]
    increments = []
    for left, right in zip(values, values[1:]):
        increments.append(0.5 * (left * left + right * right) * dt)
    total = sum(increments)
    if total <= 0.0:
        raise RuntimeError("Squared acceleration is zero.")
    running = 0.0
    begin = None
    end = None
    for index, increment in enumerate(increments):
        running += increment
        fraction = running / total
        if begin is None and fraction >= start:
            begin = series["time_s"][index + 1]
        if fraction >= stop:
            end = series["time_s"][index + 1]
            break
    return {"start_s": begin, "end_s": end, "duration_s": end - begin}


def csv_text(series):
    lines = ["time_s,acceleration_m_per_s2"]
    for time, acceleration in zip(series["time_s"], series["acceleration_m_per_s2"]):
        lines.append(f"{time:.2f},{acceleration:.12e}")
    return "\n".join(lines) + "\n"


def series_matches_csv(file_text, series, tolerance=1.0e-9):
    """The published file is the checksummed series. sine and exp can differ in the last digits."""
    normalised = file_text.replace("\r\n", "\n")
    if normalised == csv_text(series):
        return True
    rows = [line for line in normalised.strip().splitlines() if line]
    if not rows or rows[0] != "time_s,acceleration_m_per_s2":
        return False
    times = series["time_s"]
    acceleration = series["acceleration_m_per_s2"]
    if len(rows) - 1 != len(times):
        return False
    for line, time, value in zip(rows[1:], times, acceleration):
        left, right = line.split(",")
        if abs(float(left) - time) > 1.0e-12 or abs(float(right) - value) > tolerance:
            return False
    return True


def checksum(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def metadata(series, digest):
    return {
        "identity": "synthetic-modulated-sine-v1",
        "kind": "synthetic",
        "event": None,
        "station": None,
        "component": "one horizontal teaching component",
        "units": "m/s^2",
        "dt_s": series["dt_s"],
        "duration_s": series["duration_s"],
        "samples": series["samples"],
        "pga_m_per_s2": series["pga_m_per_s2"],
        "scale_after_mean_removal": series["scale_after_mean_removal"],
        "processing": [
            "modulated sine generated in academy_dyn.ground",
            "subtract the sample mean",
            "scale the peak absolute value to 1 m/s^2",
        ],
        "licence": "CC BY 4.0. Generated in this repository.",
        "sha256": digest,
        "recorded_waveform_included": False,
    }
