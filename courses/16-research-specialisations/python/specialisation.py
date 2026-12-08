"""Stored ShellBench marks. This module does not recompute the count."""

WHOLE_BUILDING_FRACTION = 0.0566346
FLOOR_FRACTION = 0.143377


def one_decimal_percent(fraction):
    return round(fraction * 1000) / 10.0


def snapshot():
    return {
        "whole_percent": one_decimal_percent(WHOLE_BUILDING_FRACTION),
        "floor_percent": one_decimal_percent(FLOOR_FRACTION),
        "lighter_buildings": 32,
        "buildings": 33,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(snapshot()))
