"""
Util functions for Python Lodash
"""
import random
import string
from typing import Any, Callable, List, Optional


def attempt(func, *args):
    """Attempts to invoke func, returning either the result or the caught error object."""
    try:
        return func(*args)
    except Exception as e:
        return e

def bind_all(object_, method_names=None):
    """Binds methods of an object to the object itself, overwriting the existing method."""
    if method_names is None:
        method_names = [k for k, v in object_.items() if callable(v)]
    for name in method_names:
        if hasattr(object_, name) and callable(getattr(object_, name)):
            setattr(object_, name, getattr(object_, name).__get__(object_))
    return object_

def cond(pairs):
    """Creates a function that iterates over pairs and invokes the corresponding function of the first pair to return truthy."""
    def wrapper(*args, **kwargs):
        for predicate, func in pairs:
            if predicate(*args, **kwargs):
                return func(*args, **kwargs)
        return None
    return wrapper

def conforms(source):
    """Creates a function that invokes the predicate properties of source with the corresponding property values of a given object."""
    def wrapper(object_):
        for key, predicate in source.items():
            value = object_.get(key) if isinstance(object_, dict) else getattr(object_, key, None)
            if not predicate(value):
                return False
        return True
    return wrapper

def constant(value):
    """Creates a function that returns value."""
    return lambda: value

def default_to(value, default_value):
    """Checks value to determine whether a default value should be returned in its place."""
    if value is None or (isinstance(value, float) and value != value):  # NaN check
        return default_value
    return value

def flow(funcs):
    """Creates a function that returns the result of invoking the given functions with the this binding of the created function."""
    def wrapper(*args, **kwargs):
        result = funcs[0](*args, **kwargs)
        for func in funcs[1:]:
            result = func(result)
        return result
    return wrapper

def flow_right(funcs):
    """This method is like _.flow except that it creates a function that invokes the given functions from right to left."""
    def wrapper(*args, **kwargs):
        result = funcs[-1](*args, **kwargs)
        for func in reversed(funcs[:-1]):
            result = func(result)
        return result
    return wrapper

def identity(value):
    """This method returns the first argument it receives."""
    return value

def iteratee(func=None):
    """Creates a function that invokes func with the arguments of the created function."""
    if func is None:
        return identity
    if callable(func):
        return func
    if isinstance(func, str):
        return lambda obj: obj.get(func) if isinstance(obj, dict) else getattr(obj, func, None)
    if isinstance(func, dict):
        return lambda obj: all(obj.get(k) == v for k, v in func.items())
    if isinstance(func, list) and len(func) == 2:
        return lambda obj: obj.get(func[0]) == func[1] if isinstance(obj, dict) else getattr(obj, func[0], None) == func[1]
    return lambda x: x

def matches(source):
    """Creates a function that performs a partial deep comparison between a given object and source."""
    def wrapper(object_):
        return is_match(object_, source)
    return wrapper

def matches_property(path, src_value):
    """Creates a function that compares the property value of path on a given object to the value."""
    def wrapper(object_):
        value = get(object_, path)
        return value == src_value
    return wrapper

def method(path, *args):
    """Creates a function that invokes the method at path of a given object."""
    def wrapper(object_):
        func = get(object_, path)
        if callable(func):
            return func(*args)
        return None
    return wrapper

def method_of(object_, *args):
    """The opposite of _.method; this method creates a function that invokes the method at a given path of object."""
    def wrapper(path):
        func = get(object_, path)
        if callable(func):
            return func(*args)
        return None
    return wrapper

def mixin(object_, source, options=None):
    """Adds all own enumerable string keyed function properties of a source object to the destination object."""
    if options is None: options = {}
    if options.get('chain', False):
        for key, value in source.items():
            if callable(value):
                object_[key] = value
    else:
        object_.update(source)
    return object_

def no_conflict():
    """Reverts the _ variable to its previous value and returns a reference to the _. function."""
    return identity

def noop():
    """A no-operation function."""
    pass

def nth_arg(n=0):
    """Creates a function that gets the argument at index n."""
    def wrapper(*args):
        if n < 0:
            return args[len(args) + n] if len(args) + n >= 0 else None
        return args[n] if n < len(args) else None
    return wrapper

def over(iteratees):
    """Creates a function that invokes iteratees with the arguments it receives and returns their results."""
    def wrapper(*args):
        return [iteratee(*args) for iteratee in iteratees]
    return wrapper

def over_every(predicates):
    """Creates a function that checks if all of the predicates return truthy when invoked with the arguments it receives."""
    def wrapper(*args):
        return all(predicate(*args) for predicate in predicates)
    return wrapper

def over_some(predicates):
    """Creates a function that checks if any of the predicates return truthy when invoked with the arguments it receives."""
    def wrapper(*args):
        return any(predicate(*args) for predicate in predicates)
    return wrapper

def property_(path):
    """Creates a function that returns the value at path of a given object."""
    def wrapper(object_):
        return get(object_, path)
    return wrapper

def property_of(object_):
    """The opposite of _.property; this method creates a function that returns the value at a given path of object."""
    def wrapper(path):
        return get(object_, path)
    return wrapper

def range_(start=0, end=None, step=1):
    """Creates an array of numbers progressing from start up to, but not including, end."""
    if end is None:
        end = start
        start = 0
    if step == 0: step = 1
    
    result = []
    if step > 0:
        current = start
        while current < end:
            result.append(current)
            current += step
    else:
        current = start
        while current > end:
            result.append(current)
            current += step
    return result

def range_right(start=0, end=None, step=1):
    """This method is like _.range except that it populates values in descending order."""
    return list(reversed(range_(start, end, step)))

def stub_array():
    """A method that returns an empty array."""
    return []

def stub_false():
    """A method that returns false."""
    return False

def stub_object():
    """A method that returns an empty object."""
    return {}

def stub_string():
    """A method that returns an empty string."""
    return ''

def stub_true():
    """A method that returns true."""
    return True

def times(n, iteratee=None):
    """Invokes the iteratee n times, returning an array of the results of each invocation."""
    if iteratee is None: iteratee = identity
    return [iteratee(i) for i in range(n)]

def to_path(value):
    """Converts value to a property path array."""
    if isinstance(value, str):
        return value.replace('[', '.').replace(']', '').split('.')
    if isinstance(value, list):
        return value
    return [value]

def unique_id(prefix=''):
    """Generates a unique ID."""
    import uuid
    return f"{prefix}{uuid.uuid4().hex[:8]}"

# Helper functions needed by other functions
def get(object_, path, default_value=None):
    """Gets the value at path of object."""
    if isinstance(path, str):
        parts = path.split('.')
    else:
        parts = list(path)
    current = object_
    for part in parts:
        if isinstance(current, dict) and part in current:
            current = current[part]
        elif isinstance(current, (list, tuple)):
            try:
                current = current[int(part)]
            except (ValueError, IndexError):
                return default_value
        else:
            return default_value
    return current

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
