"""
Number utility functions for Python Lodash
"""
import random as random_module
from typing import Union


def clamp(number, lower, upper):
    """Clamps number within the inclusive lower and upper bounds."""
    return max(lower, min(number, upper))

def in_range(number, start=0, end=None):
    """Checks if n is between start and up to, but not including, end."""
    if end is None:
        end = start
        start = 0
    if start > end:
        start, end = end, start
    return start <= number < end

def random_(lower=0, upper=1, floating=False):
    """Produces a random number between the inclusive lower and upper bounds."""
    if floating:
        return random_module.uniform(lower, upper)
    return random_module.randint(int(lower), int(upper))
