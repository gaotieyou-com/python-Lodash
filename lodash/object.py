"""
Object utility functions for Python Lodash
"""
import copy
import inspect
from typing import Any, Callable, Optional


def _call_func(func, *args):
    """Helper to call a function with the right number of args."""
    try:
        sig = inspect.signature(func)
        params = list(sig.parameters.values())
        max_args = len(params)
        if any(p.kind == inspect.Parameter.VAR_POSITIONAL for p in params):
            return func(*args)
        return func(*args[:max_args])
    except (ValueError, TypeError):
        try:
            return func(*args)
        except TypeError:
            return func(args[0])


def assign(object_, *sources):
    """Assigns own enumerable string keyed properties of source objects to the destination object."""
    result = copy.copy(object_) if isinstance(object_, dict) else {}
    for source in sources:
        if isinstance(source, dict):
            result.update(source)
    return result

assignIn = assign

def assign_in_with(object_, *sources, customizer=None):
    """This method is like _.assignIn except that it accepts customizer which is invoked to produce the assigned values."""
    result = copy.copy(object_) if isinstance(object_, dict) else {}
    for source in sources:
        if isinstance(source, dict):
            for key, value in source.items():
                if customizer:
                    custom_value = customizer(result.get(key), value, key, result, source)
                    if custom_value is not None:
                        result[key] = custom_value
                    else:
                        result[key] = value
                else:
                    result[key] = value
    return result

assignInWith = assign_in_with

def assign_with(object_, *sources, customizer=None):
    """This method is like _.assign except that it accepts customizer which is invoked to produce the assigned values."""
    result = copy.copy(object_) if isinstance(object_, dict) else {}
    for source in sources:
        if isinstance(source, dict):
            for key, value in source.items():
                if customizer:
                    custom_value = customizer(result.get(key), value, key, result, source)
                    if custom_value is not None:
                        result[key] = custom_value
                    else:
                        result[key] = value
                else:
                    result[key] = value
    return result

assignWith = assign_with

def at(object_, *paths):
    """Creates an array of values corresponding to paths of object."""
    result = []
    for path in paths:
        if isinstance(path, str):
            parts = path.split('.')
        else:
            parts = list(path)
        current = object_
        found = True
        for part in parts:
            if isinstance(current, dict) and part in current:
                current = current[part]
            else:
                found = False
                break
        result.append(current if found else None)
    return result

def create(prototype, properties=None):
    """Creates an object that inherits from the prototype object."""
    if properties is None: properties = {}
    class Obj(dict):
        pass
    obj = Obj()
    if isinstance(prototype, dict):
        obj.update(prototype)
    obj.update(properties)
    return obj

def defaults(object_, *sources):
    """Assigns own and inherited enumerable string keyed properties of source objects to the destination object for all destination properties that resolve to undefined."""
    result = copy.copy(object_) if isinstance(object_, dict) else {}
    for source in sources:
        if isinstance(source, dict):
            for key, value in source.items():
                if key not in result:
                    result[key] = value
    return result

def defaults_deep(object_, *sources):
    """This method is like _.defaults except that it recursively assigns default properties."""
    result = copy.deepcopy(object_) if isinstance(object_, dict) else {}
    for source in sources:
        if isinstance(source, dict):
            for key, value in source.items():
                if key not in result:
                    result[key] = copy.deepcopy(value)
                elif isinstance(result[key], dict) and isinstance(value, dict):
                    result[key] = defaults_deep(result[key], value)
    return result

def to_pairs(object_):
    """Creates an array of own enumerable string keyed-value pairs for object."""
    if isinstance(object_, dict):
        return list(object_.items())
    return []

entries = to_pairs

def to_pairs_in(object_):
    """Creates an array of own and inherited enumerable string keyed-value pairs for object."""
    result = []
    if isinstance(object_, dict):
        result.extend(object_.items())
    return result

entriesIn = to_pairs_in

def find_key(object_, predicate=None):
    """This method is like _.find except that it returns the key of the first element predicate returns truthy for."""
    if predicate is None: predicate = lambda x: x
    for key, value in object_.items():
        if predicate(value, key, object_): return key
    return None

def find_last_key(object_, predicate=None):
    """This method is like _.findKey except that it iterates over elements of a collection in the opposite order."""
    if predicate is None: predicate = lambda x: x
    keys = list(object_.keys())
    for key in reversed(keys):
        if predicate(object_[key], key, object_): return key
    return None

def for_in(object_, iteratee=None):
    """Iterates over own and inherited enumerable string keyed properties of an object."""
    if iteratee is None: iteratee = lambda x: x
    for key, value in object_.items():
        if _call_func(iteratee, value, key, object_) is False: break
    return object_

forIn = for_in

def for_in_right(object_, iteratee=None):
    """This method is like _.forIn except that it iterates over properties of object in the opposite order."""
    if iteratee is None: iteratee = lambda x: x
    keys = list(object_.keys())
    for key in reversed(keys):
        if _call_func(iteratee, object_[key], key, object_) is False: break
    return object_

forInRight = for_in_right

def for_own(object_, iteratee=None):
    """Iterates over own enumerable string keyed properties of an object."""
    if iteratee is None: iteratee = lambda x: x
    for key, value in object_.items():
        if _call_func(iteratee, value, key, object_) is False: break
    return object_

forOwn = for_own

def for_own_right(object_, iteratee=None):
    """This method is like _.forOwn except that it iterates over properties of object in the opposite order."""
    if iteratee is None: iteratee = lambda x: x
    keys = list(object_.keys())
    for key in reversed(keys):
        if _call_func(iteratee, object_[key], key, object_) is False: break
    return object_

forOwnRight = for_own_right

def functions(object_):
    """Creates an array of function property names from own enumerable properties of object."""
    return [key for key, value in object_.items() if callable(value)]

def functions_in(object_):
    """Creates an array of function property names from own and inherited enumerable properties."""
    return functions(object_)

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

def has(object_, path):
    """Checks if path is a direct property of object."""
    if isinstance(path, str):
        parts = path.split('.')
    else:
        parts = list(path)
    current = object_
    for part in parts:
        if isinstance(current, dict) and part in current:
            current = current[part]
        else:
            return False
    return True

def has_in(object_, path):
    """Checks if path is a direct or inherited property of object."""
    return has(object_, path)

def invert(object_):
    """Creates an object composed of the inverted keys and values of object."""
    return {v: k for k, v in object_.items()}

def invert_by(object_, iteratee=None):
    """This method is like _.invert except that the inverted object is generated from the results of running each element of object thru iteratee."""
    result = {}
    for key, value in object_.items():
        new_key = _call_func(iteratee, value, key, object_) if iteratee else value
        if new_key not in result:
            result[new_key] = []
        result[new_key].append(key)
    return result

def invoke(object_, path, *args):
    """Invokes the method at path of object."""
    if isinstance(path, str):
        parts = path.split('.')
    else:
        parts = list(path)
    
    method_path = parts[:-1]
    method_name = parts[-1]
    current = object_
    
    for part in method_path:
        if isinstance(current, dict):
            current = current.get(part)
        else:
            current = getattr(current, part, None)
    
    if current is None: return None
    method = getattr(current, method_name, None)
    if method and callable(method):
        return method(*args)
    return None

def keys(object_):
    """Creates an array of the own enumerable property names of object."""
    if isinstance(object_, dict):
        return list(object_.keys())
    return []

def keys_in(object_):
    """Creates an array of the own and inherited enumerable property names of object."""
    return keys(object_)

def map_keys(object_, iteratee=None):
    """The opposite of _.mapValues; this method creates an object with the same values as object and keys generated by running each own enumerable string keyed property of object thru iteratee."""
    if iteratee is None: iteratee = lambda x: x
    result = {}
    for key, value in object_.items():
        new_key = _call_func(iteratee, value, key, object_)
        result[new_key] = value
    return result

def map_values(object_, iteratee=None):
    """Creates an object with the same keys as object and values generated by running each own enumerable string keyed property of object thru iteratee."""
    if iteratee is None: iteratee = lambda x: x
    result = {}
    for key, value in object_.items():
        result[key] = _call_func(iteratee, value, key, object_)
    return result

def merge(object_, *sources):
    """This method is like _.assign except that it recursively merges own and inherited enumerable string keyed properties of source objects into the destination object."""
    result = copy.deepcopy(object_) if isinstance(object_, dict) else {}
    for source in sources:
        if isinstance(source, dict):
            for key, value in source.items():
                if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                    result[key] = merge(result[key], value)
                else:
                    result[key] = copy.deepcopy(value)
    return result

def merge_with(object_, *sources, customizer=None):
    """This method is like _.merge except that it accepts customizer which is invoked to produce the merged values."""
    result = copy.deepcopy(object_) if isinstance(object_, dict) else {}
    for source in sources:
        if isinstance(source, dict):
            for key, value in source.items():
                if customizer:
                    custom_value = customizer(result.get(key), value, key, result, source)
                    if custom_value is not None:
                        result[key] = custom_value
                    elif key in result and isinstance(result[key], dict) and isinstance(value, dict):
                        result[key] = merge_with(result[key], value, customizer=customizer)
                    else:
                        result[key] = copy.deepcopy(value)
                elif key in result and isinstance(result[key], dict) and isinstance(value, dict):
                    result[key] = merge(result[key], value)
                else:
                    result[key] = copy.deepcopy(value)
    return result

def omit(object_, paths):
    """The opposite of _.pick; this method creates an object composed of the own and inherited enumerable property paths of object that are not omitted."""
    if isinstance(paths, str): paths = [paths]
    result = copy.copy(object_)
    for path in paths:
        if isinstance(path, str):
            parts = path.split('.')
        else:
            parts = list(path)
        
        if len(parts) == 1:
            result.pop(parts[0], None)
        else:
            current = result
            for part in parts[:-1]:
                if isinstance(current, dict) and part in current:
                    current = current[part]
                else:
                    break
            else:
                if isinstance(current, dict):
                    current.pop(parts[-1], None)
    return result

def omit_by(object_, predicate=None):
    """The opposite of _.pickBy; this method creates an object composed of the own and inherited enumerable string keyed properties of object that predicate doesn't return truthy for."""
    if predicate is None: predicate = lambda x: x
    return {k: v for k, v in object_.items() if not predicate(v, k, object_)}

def pick(object_, paths):
    """Creates an object composed of the picked object properties."""
    if isinstance(paths, str): paths = [paths]
    result = {}
    for path in paths:
        if isinstance(path, str):
            parts = path.split('.')
        else:
            parts = list(path)
        
        current = object_
        for part in parts:
            if isinstance(current, dict) and part in current:
                current = current[part]
            else:
                current = None
                break
        if current is not None:
            if len(parts) == 1:
                result[parts[0]] = current
            else:
                # Set nested value
                obj = result
                for part in parts[:-1]:
                    if part not in obj: obj[part] = {}
                    obj = obj[part]
                obj[parts[-1]] = current
    return result

def pick_by(object_, predicate=None):
    """Creates an object composed of the own string keyed properties of object that predicate returns truthy for."""
    if predicate is None: predicate = lambda x: x
    return {k: v for k, v in object_.items() if predicate(v, k, object_)}

def result(object_, path, default_value=None):
    """This method is like _.get except that if the resolved value is a function it's invoked with the this binding of its parent object and its result is returned."""
    value = get(object_, path)
    if value is None: return default_value
    if callable(value): return value()
    return value

def set_(object_, path, value):
    """Sets the value at path of object."""
    if isinstance(path, str):
        parts = path.split('.')
    else:
        parts = list(path)
    
    current = object_
    for part in parts[:-1]:
        if part not in current or not isinstance(current[part], dict):
            current[part] = {}
        current = current[part]
    current[parts[-1]] = value
    return object_

def set_with(object_, path, value, customizer=None):
    """This method is like _.set except that it accepts customizer which is invoked to produce the objects of path."""
    if customizer:
        custom_value = customizer(object_, path, value)
        if custom_value is not None:
            return custom_value
    return set_(object_, path, value)

def transform(object_, iteratee=None, accumulator=None):
    """An alternative to _.reduce; this method transforms object to a new accumulator object."""
    if iteratee is None: iteratee = lambda a, x: x
    if accumulator is None:
        if isinstance(object_, dict):
            accumulator = {}
        elif isinstance(object_, list):
            accumulator = []
    
    for key, value in (object_.items() if isinstance(object_, dict) else enumerate(object_)):
        result = iteratee(accumulator, value, key, object_)
        if result is False: break
    return accumulator

def unset(object_, path):
    """Removes the property at path of object."""
    if isinstance(path, str):
        parts = path.split('.')
    else:
        parts = list(path)
    
    current = object_
    for part in parts[:-1]:
        if isinstance(current, dict) and part in current:
            current = current[part]
        else:
            return False
    if isinstance(current, dict) and parts[-1] in current:
        del current[parts[-1]]
        return True
    return False

def update(object_, path, updater):
    """This method is like _.set except that accepts updater to produce the value to be set."""
    value = get(object_, path)
    new_value = updater(value)
    return set_(object_, path, new_value)

def update_with(object_, path, updater, customizer=None):
    """This method is like _.update except that it accepts customizer which is invoked to produce the objects of path."""
    if customizer:
        custom_value = customizer(object_, path, updater)
        if custom_value is not None:
            return custom_value
    return update(object_, path, updater)

def values(object_):
    """Creates an array of the own enumerable string keyed property values of object."""
    if isinstance(object_, dict):
        return list(object_.values())
    return []

def values_in(object_):
    """Creates an array of the own and inherited enumerable string keyed property values of object."""
    return values(object_)
