# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Wrong on purpose. Exact equality is the wrong test for this sum.

Run: python exercises/lesson11_weak_assert.py
The first print is False. The difference is not a modelling result.
Do not copy this comparison into pytest.
"""

left = 0.1 + 0.2
print("equal", left == 0.3)
print("difference", left - 0.3)
