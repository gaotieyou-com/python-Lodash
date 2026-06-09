"""
Lang utility functions for Python Lodash
"""
import copy as copy_module
import re
import math
from typing import Any


def cast_array(value=None):
    """Casts value as an array if it's not one."""
    if value is None: return []
    return value if isinstance(value, list) else [value]

def clone(value):
    """Creates a shallow clone of value."""
    if isinstance(value, (list, dict)):
        return value.copy()
    return value

def clone_deep(value):
    """This method is like _.clone except that it recursively clones value."""
    return copy_module.deepcopy(value)

def clone_deep_with(value, customizer=None):
    """This method is like _.cloneWith except that it recursively clones value."""
    if customizer:
        result = customizer(value)
        if result is not None: return result
    return copy_module.deepcopy(value)

def clone_with(value, customizer=None):
    """This method is like _.clone except that it accepts customizer which is invoked to produce the cloned value."""
    if customizer:
        result = customizer(value)
        if result is not None: return result
    return clone(value)

def conforms_to(object_, source):
    """Checks if object conforms to source by invoking the predicate properties of source with the corresponding property values of object."""
    for key, predicate in source.items():
        if not predicate(object_.get(key) if isinstance(object_, dict) else getattr(object_, key, None)):
            return False
    return True

def eq(value, other):
    """Performs a SameValueZero comparison between two values to determine if they are equivalent."""
    if value is other: return True
    if value != value and other != other: return True  # NaN check
    return False

def gt(value, other):
    """Checks if value is greater than other."""
    return value > other

def gte(value, other):
    """Checks if value is greater than or equal to other."""
    return value >= other

def is_arguments(value):
    """Checks if value is likely an arguments object."""
    return hasattr(value, '__class__') and value.__class__.__name__ == 'arguments'

def is_array(value):
    """Checks if value is classified as an Array object."""
    return isinstance(value, list)

def is_array_buffer(value):
    """Checks if value is classified as an ArrayBuffer object."""
    return hasattr(value, '__class__') and 'ArrayBuffer' in str(type(value))

def is_array_like(value):
    """Checks if value is array-like."""
    if isinstance(value, (list, tuple, str, bytes)): return True
    return hasattr(value, '__len__')

def is_array_like_object(value):
    """Checks if value is array-like but not a string."""
    return is_array_like(value) and not isinstance(value, str)

def is_boolean(value):
    """Checks if value is classified as a boolean primitive or object."""
    return isinstance(value, bool)

def is_buffer(value):
    """Checks if value is a buffer."""
    return isinstance(value, (bytes, bytearray))

def is_date(value):
    """Checks if value is classified as a Date object."""
    import datetime
    return isinstance(value, (datetime.date, datetime.datetime))

def is_element(value):
    """Checks if value is likely a DOM element."""
    return hasattr(value, 'tagName') and hasattr(value, 'getAttribute')

def is_empty(value):
    """Checks if value is an empty object, collection, map, or set."""
    if value is None: return True
    if isinstance(value, (str, list, tuple, dict, set)):
        return len(value) == 0
    return not bool(value)

def is_equal(value, other):
    """Performs a deep comparison between two values to determine if they are equivalent."""
    return value == other

def is_equal_with(value, other, customizer=None):
    """This method is like _.isEqual except that it accepts customizer which is invoked to compare values."""
    if customizer:
        result = customizer(value, other)
        if result is not None: return result
    return is_equal(value, other)

def is_error(value):
    """Checks if value is an Error, EvalError, RangeError, ReferenceError, SyntaxError, TypeError, or URIError object."""
    return isinstance(value, Exception)

def is_finite(value):
    """Checks if value is a finite primitive number."""
    if isinstance(value, (int, float)):
        return math.isfinite(value)
    return False

def is_function(value):
    """Checks if value is classified as a Function object."""
    return callable(value)

def is_integer(value):
    """Checks if value is an integer."""
    return isinstance(value, int) and not isinstance(value, bool)

def is_length(value):
    """Checks if value is suitable for use as the length of an array-like object."""
    return isinstance(value, (int, float)) and value >= 0 and value == int(value) and value <= 2**53 - 1

def is_map(value):
    """Checks if value is classified as a Map object."""
    return isinstance(value, dict)

def is_match(object_, source):
    """Performs a partial deep comparison between object and source to determine if object contains equivalent property values."""
    if not isinstance(object_, dict) or not isinstance(source, dict):
        return object_ == source
    for key, value in source.items():
        if key not in object_:
            return False
        if isinstance(value, dict):
            if not is_match(object_[key], value):
                return False
        elif object_[key] != value:
            return False
    return True

def is_match_with(object_, source, customizer=None):
    """This method is like _.isMatch except that it accepts customizer which is invoked to compare values."""
    if customizer:
        for key in source:
            if key in object_:
                result = customizer(object_[key], source[key], key, object_, source)
                if result is not None: return result
    return is_match(object_, source)

def is_nan(value):
    """Checks if value is NaN."""
    if isinstance(value, (int, float)):
        return math.isnan(value) if isinstance(value, float) else False
    return False

def is_native(value):
    """Checks if value is a native function."""
    return callable(value) and hasattr(value, '__module__') and value.__module__ == 'builtins'

def is_nil(value):
    """Checks if value is null or undefined."""
    return value is None

def is_null(value):
    """Checks if value is null."""
    return value is None

def is_number(value):
    """Checks if value is classified as a Number primitive or object."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)

def is_object(value):
    """Checks if value is the language type of Object."""
    return value is not None and isinstance(value, (dict, list, object))

def is_object_like(value):
    """Checks if value is object-like."""
    return value is not None and isinstance(value, (dict, list, tuple, set))

def is_plain_object(value):
    """Checks if value is a plain object."""
    if not isinstance(value, dict): return False
    return True

def is_reg_exp(value):
    """Checks if value is classified as a RegExp object."""
    return isinstance(value, type(re.compile('')))

def is_safe_integer(value):
    """Checks if value is a safe integer."""
    return isinstance(value, int) and abs(value) <= 2**53 - 1

def is_set(value):
    """Checks if value is classified as a Set object."""
    return isinstance(value, set)

def is_string(value):
    """Checks if value is classified as a String primitive or object."""
    return isinstance(value, str)

def is_symbol(value):
    """Checks if value is classified as a Symbol primitive or object."""
    return False  # Python doesn't have symbols

def is_typed_array(value):
    """Checks if value is classified as a typed array."""
    return hasattr(value, '__class__') and 'Array' in str(type(value)) and hasattr(value, 'dtype')

def is_undefined(value):
    """Checks if value is undefined."""
    return value is None

def is_weak_map(value):
    """Checks if value is classified as a WeakMap object."""
    return hasattr(value, '__class__') and 'WeakMap' in str(type(value))

def is_weak_set(value):
    """Checks if value is classified as a WeakSet object."""
    return hasattr(value, '__class__') and 'WeakSet' in str(type(value))

def lt(value, other):
    """Checks if value is less than other."""
    return value < other

def lte(value, other):
    """Checks if value is less than or equal to other."""
    return value <= other

def to_array(value):
    """Converts value to an array."""
    if isinstance(value, (list, tuple)): return list(value)
    if isinstance(value, dict): return list(value.values())
    if isinstance(value, str): return list(value)
    return [value]

def to_finite(value):
    """Converts value to a finite number."""
    try:
        result = float(value)
        return result if math.isfinite(result) else 0
    except (ValueError, TypeError):
        return 0

def to_integer(value):
    """Converts value to an integer."""
    try:
        return int(float(value))
    except (ValueError, TypeError):
        return 0

def to_length(value):
    """Converts value to an integer suitable for use as the length of an array-like object."""
    result = to_integer(value)
    return max(0, min(result, 2**53 - 1))

def to_number(value):
    """Converts value to a number."""
    try:
        return float(value)
    except (ValueError, TypeError):
        return 0

def to_plain_object(value):
    """Converts value to a plain object flattening the inherited enumerable string keyed properties of own objects."""
    if isinstance(value, dict): return dict(value)
    if hasattr(value, '__dict__'): return vars(value)
    return {'value': value}

def to_safe_integer(value):
    """Converts value to a safe integer."""
    result = to_integer(value)
    return max(-(2**53 - 1), min(result, 2**53 - 1))

def to_string(value):
    """Converts value to a string."""
    if value is None: return ''
    return str(value)
