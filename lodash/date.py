"""
Date utility functions for Python Lodash
"""
import time


def now() -> float:
    """Gets the timestamp of the number of milliseconds that have elapsed since the Unix epoch."""
    return time.time() * 1000
