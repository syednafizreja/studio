"""Von Mises two-bar arch. A limit point in closed form sampling, not a shell element."""

import math

HALF_SPAN_M = 1.0
RISE_M = 0.2
EA_N = 1.0e6
SAMPLES = 4000
IMPERFECT_DROP_M = 0.02


def bar_length(height_m, half_span_m=HALF_SPAN_M):
    return math.sqrt(half_span_m * half_span_m + height_m * height_m)


def load_at(drop_m, rise_m=RISE_M, half_span_m=HALF_SPAN_M, ea_n=EA_N, slack_length_m=None):
    """Downward load in equilibrium at a crown drop measured from the named rise.

    drop_m = 0 is the stress-free crown when slack_length_m is the length at that rise.
    Compression is a negative bar force. The returned load is positive downward.
    """
    height = rise_m - drop_m
    length = bar_length(height, half_span_m)
    slack = bar_length(rise_m, half_span_m) if slack_length_m is None else slack_length_m
    force = ea_n * (length - slack) / slack
    return -2.0 * force * height / length


def peak_load(rise_m=RISE_M, slack_length_m=None, samples=SAMPLES):
    """Largest sampled downward load on the way from the crown to the supports."""
    best = 0.0
    best_drop = 0.0
    for step in range(1, samples):
        drop = rise_m * step / samples
        value = load_at(drop, rise_m=rise_m, slack_length_m=slack_length_m)
        if value > best:
            best = value
            best_drop = drop
    return best, best_drop


def newton_step(drop_m, target_n, rise_m=RISE_M, slack_length_m=None, step_m=1.0e-6):
    """One Newton correction of drop so that the arch load equals target_n."""
    here = load_at(drop_m, rise_m=rise_m, slack_length_m=slack_length_m)
    ahead = load_at(drop_m + step_m, rise_m=rise_m, slack_length_m=slack_length_m)
    behind = load_at(drop_m - step_m, rise_m=rise_m, slack_length_m=slack_length_m)
    slope = (ahead - behind) / (2.0 * step_m)
    if slope == 0.0:
        raise ValueError("the tangent is flat")
    return drop_m - (here - target_n) / slope


def converge_drop(target_n, start_m=0.01, rounds=12, rise_m=RISE_M, slack_length_m=None):
    """Repeat Newton corrections. One correction is not this result."""
    drop = start_m
    for _ in range(rounds):
        drop = newton_step(drop, target_n, rise_m=rise_m, slack_length_m=slack_length_m)
    return drop
