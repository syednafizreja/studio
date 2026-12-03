# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Closed forms beside the discrete model."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem

print("bar_closed_m", fem.bar_extension_m())
print("bar_discrete_m", fem.two_bar()["u"][-1])
print("beam_closed_m", fem.exact_point_down_m())
print("beam_discrete_m", fem.classroom_beam()["down_m"])
print("one_element_moment_n_m", fem.one_element_beam()["moment_n_m"])
print("The closed form is the comparator. The one-element moment is not that comparator.")
