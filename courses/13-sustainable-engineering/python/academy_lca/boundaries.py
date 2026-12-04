"""Rankings under two stated boundaries. A tie is its own result."""

from __future__ import annotations


def winner(left: float, right: float) -> str:
    if left == right:
        return "tie"
    return "left" if left < right else "right"


def boundary_reverses(screen_left: float, screen_right: float, wider_left: float, wider_right: float) -> bool:
    first = winner(screen_left, screen_right)
    second = winner(wider_left, wider_right)
    return first != second and "tie" not in (first, second)
