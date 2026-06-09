"""
Math utility functions for Python Lodash
"""
from typing import List, Any, Callable, Optional
import math


def add(augend, addend):
    """Adds two numbers."""
    return augend + addend

def ceil(number, precision=0):
    """Computes number rounded up to precision."""
    if precision == 0:
        return math.ceil(number)
    factor = 10 ** precision
    return math.ceil(number * factor) / factor

def divide(dividend, divisor):
    """Divide two numbers."""
    return dividend / divisor if divisor != 0 else 0

def floor(number, precision=0):
    """Computes number rounded down to precision."""
    if precision == 0:
        return math.floor(number)
    factor = 10 ** precision
    return math.floor(number * factor) / factor

def max_(array):
    """Computes the maximum value of array."""
    if not array: return None
    return max(array)

def max_by(array, iteratee=None):
    """This method is like _.max except that it accepts iteratee which is invoked for each element to generate the criterion by which the value is ranked."""
    if not array: return None
    if iteratee is None: return max(array)
    return max(array, key=iteratee)

def mean(array):
    """Computes the mean of the values in array."""
    if not array: return 0
    return sum(array) / len(array)

def mean_by(array, iteratee=None):
    """This method is like _.mean except that it accepts iteratee which is invoked for each element to generate the value to be averaged."""
    if not array: return 0
    if iteratee is None: return mean(array)
    return sum(iteratee(x) for x in array) / len(array)

def min_(array):
    """Computes the minimum value of array."""
    if not array: return None
    return min(array)

def min_by(array, iteratee=None):
    """This method is like _.min except that it accepts iteratee which is invoked for each element to generate the criterion by which the value is ranked."""
    if not array: return None
    if iteratee is None: return min(array)
    return min(array, key=iteratee)

def multiply(multiplier, multiplicand):
    """Multiply two numbers."""
    return multiplier * multiplicand

def round_(number, precision=0):
    """Computes number rounded to precision."""
    if precision == 0:
        return round(number)
    factor = 10 ** precision
    return round(number * factor) / factor

def subtract(minuend, subtrahend):
    """Subtract two numbers."""
    return minuend - subtrahend

def sum_(array):
    """Computes the sum of the values in array."""
    return sum(array) if array else 0

def sum_by(array, iteratee=None):
    """This method is like _.sum except that it accepts iteratee which is invoked for each element to generate the value to be summed."""
    if not array: return 0
    if iteratee is None: return sum(array)
    return sum(iteratee(x) for x in array)
