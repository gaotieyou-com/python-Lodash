"""
Collection utility functions for Python Lodash
"""
from typing import Any, Callable, Optional
import random
import copy
import inspect


def _call_func(func, *args):
    """Helper to call a function with the right number of args."""
    try:
        sig = inspect.signature(func)
        params = list(sig.parameters.values())
        # Count required positional parameters
        required = sum(1 for p in params if p.default is inspect.Parameter.empty 
                       and p.kind in (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD))
        max_args = len(params)
        # If function accepts variable args (*args), pass all
        if any(p.kind == inspect.Parameter.VAR_POSITIONAL for p in params):
            return func(*args)
        # Otherwise pass only what it can accept
        return func(*args[:max_args])
    except (ValueError, TypeError):
        # If we can't inspect, try with 1 arg first, then more
        try:
            return func(*args)
        except TypeError:
            return func(args[0])


def count_by(collection, iteratee=None):
    result = {}
    items = collection.items() if isinstance(collection, dict) else enumerate(collection)
    for key, value in items:
        k = _call_func(iteratee, value, key, collection) if iteratee else value
        result[k] = result.get(k, 0) + 1
    return result

def each(collection, iteratee=None):
    if iteratee is None:
        return collection
    if isinstance(collection, dict):
        for k, v in collection.items():
            if _call_func(iteratee, v, k, collection) is False: break
    else:
        for i, v in enumerate(collection):
            if _call_func(iteratee, v, i, collection) is False: break
    return collection

forEach = each

def each_right(collection, iteratee=None):
    if iteratee is None:
        return collection
    if isinstance(collection, dict):
        items = list(collection.items())
        for k, v in reversed(items):
            if _call_func(iteratee, v, k, collection) is False: break
    else:
        for i in range(len(collection) - 1, -1, -1):
            if _call_func(iteratee, collection[i], i, collection) is False: break
    return collection

forEachRight = each_right

def every(collection, predicate=None):
    if predicate is None:
        predicate = lambda x: x
    if isinstance(collection, dict):
        return all(_call_func(predicate, v, k, collection) for k, v in collection.items())
    return all(_call_func(predicate, v, i, collection) for i, v in enumerate(collection))

def filter_(collection, predicate=None):
    if predicate is None:
        predicate = lambda x: x
    if isinstance(collection, dict):
        return {k: v for k, v in collection.items() if _call_func(predicate, v, k, collection)}
    return [v for i, v in enumerate(collection) if _call_func(predicate, v, i, collection)]

def find_(collection, predicate=None, from_index=0):
    if predicate is None:
        predicate = lambda x: x
    if isinstance(collection, dict):
        for k, v in collection.items():
            if _call_func(predicate, v, k, collection): return v
    else:
        for i in range(from_index, len(collection)):
            if _call_func(predicate, collection[i], i, collection): return collection[i]
    return None

def find_last(collection, predicate=None, from_index=None):
    if predicate is None:
        predicate = lambda x: x
    if isinstance(collection, dict):
        items = list(collection.items())
        for k, v in reversed(items):
            if _call_func(predicate, v, k, collection): return v
    else:
        if from_index is None: from_index = len(collection) - 1
        for i in range(from_index, -1, -1):
            if _call_func(predicate, collection[i], i, collection): return collection[i]
    return None

def flat_map(collection, iteratee=None):
    if iteratee is None: iteratee = lambda x: x
    result = []
    if isinstance(collection, dict):
        for k, v in collection.items():
            mapped = _call_func(iteratee, v, k, collection)
            if isinstance(mapped, list): result.extend(mapped)
            else: result.append(mapped)
    else:
        for i, v in enumerate(collection):
            mapped = _call_func(iteratee, v, i, collection)
            if isinstance(mapped, list): result.extend(mapped)
            else: result.append(mapped)
    return result

def flat_map_deep(collection, iteratee=None):
    def _flatten(item):
        if isinstance(item, list):
            result = []
            for sub in item: result.extend(_flatten(sub))
            return result
        return [item]
    mapped = flat_map(collection, iteratee)
    return _flatten(mapped)

def flat_map_depth(collection, iteratee=None, depth=1):
    def _flatten(item, d):
        if isinstance(item, list) and d > 0:
            result = []
            for sub in item: result.extend(_flatten(sub, d - 1))
            return result
        return [item] if not isinstance(item, list) else item
    mapped = flat_map(collection, iteratee)
    return _flatten(mapped, depth)

def group_by(collection, iteratee=None):
    result = {}
    if iteratee is None: iteratee = lambda x: x
    items = collection.items() if isinstance(collection, dict) else enumerate(collection)
    for key, value in items:
        k = _call_func(iteratee, value, key, collection) if callable(iteratee) else iteratee
        if k not in result: result[k] = []
        result[k].append(value)
    return result

def includes(collection, value, from_index=0):
    if isinstance(collection, dict):
        return value in collection.values()
    elif isinstance(collection, str):
        return value in collection
    return value in collection[from_index:]

def invoke_map(collection, path, *args):
    def get_path(obj, path):
        parts = path.split('.') if isinstance(path, str) else path
        current = obj
        for part in parts:
            if isinstance(current, dict): current = current.get(part)
            else: current = getattr(current, part, None)
        return current
    result = []
    items = collection.values() if isinstance(collection, dict) else collection
    for item in items:
        method = get_path(item, path)
        if callable(method): result.append(method(*args))
        else: result.append(method)
    return result

def key_by(collection, iteratee=None):
    if iteratee is None: iteratee = lambda x: x
    result = {}
    items = collection.items() if isinstance(collection, dict) else enumerate(collection)
    for key, value in items:
        k = _call_func(iteratee, value, key, collection) if callable(iteratee) else iteratee
        result[k] = value
    return result

def map_(collection, iteratee=None):
    if iteratee is None: iteratee = lambda x: x
    if isinstance(collection, dict):
        return [_call_func(iteratee, v, k, collection) for k, v in collection.items()]
    return [_call_func(iteratee, v, i, collection) for i, v in enumerate(collection)]

def order_by(collection, iteratees=None, orders=None):
    if iteratees is None: iteratees = [lambda x: x]
    if isinstance(iteratees, Callable): iteratees = [iteratees]
    if orders is None: orders = ['asc'] * len(iteratees)
    if isinstance(orders, str): orders = [orders]
    
    items = list(collection)
    for it, order in reversed(list(zip(iteratees, orders))):
        items.sort(key=lambda x: it(x) if callable(it) else x, reverse=(order == 'desc'))
    return items

def partition(collection, predicate=None):
    if predicate is None: predicate = lambda x: x
    truthy, falsy = [], []
    if isinstance(collection, dict):
        for k, v in collection.items():
            (truthy if _call_func(predicate, v, k, collection) else falsy).append(v)
    else:
        for i, v in enumerate(collection):
            (truthy if _call_func(predicate, v, i, collection) else falsy).append(v)
    return [truthy, falsy]

def reduce_(collection, iteratee=None, accumulator=None):
    if iteratee is None: iteratee = lambda a, x: x
    if isinstance(collection, dict):
        items = list(collection.items())
    else:
        items = list(enumerate(collection))
    
    start = 0
    if accumulator is None and items:
        if isinstance(collection, dict):
            accumulator = items[0][1]
        else:
            accumulator = items[0][1]
        start = 1
    
    for i in range(start, len(items)):
        k, v = items[i]
        accumulator = _call_func(iteratee, accumulator, v, k, collection)
    return accumulator

def reduce_right(collection, iteratee=None, accumulator=None):
    if iteratee is None: iteratee = lambda a, x: x
    if isinstance(collection, dict):
        items = list(reversed(list(collection.items())))
    else:
        items = [(i, collection[i]) for i in range(len(collection) - 1, -1, -1)]
    
    if accumulator is None and items:
        accumulator = items[0][1]
        items = items[1:]
    
    for k, v in items:
        accumulator = _call_func(iteratee, accumulator, v, k, collection)
    return accumulator

def reject(collection, predicate=None):
    if predicate is None: predicate = lambda x: x
    if isinstance(collection, dict):
        return {k: v for k, v in collection.items() if not _call_func(predicate, v, k, collection)}
    return [v for i, v in enumerate(collection) if not _call_func(predicate, v, i, collection)]

def sample(collection):
    items = list(collection.values()) if isinstance(collection, dict) else list(collection)
    return random.choice(items) if items else None

def sample_size(collection, n=1):
    items = list(collection.values()) if isinstance(collection, dict) else list(collection)
    return random.sample(items, min(n, len(items)))

def shuffle(collection):
    items = list(collection.values()) if isinstance(collection, dict) else list(collection)
    random.shuffle(items)
    return items

def size(collection):
    if isinstance(collection, (dict, list, str, set, tuple)): return len(collection)
    return len(list(collection))

def some(collection, predicate=None):
    if predicate is None: predicate = lambda x: x
    if isinstance(collection, dict):
        return any(_call_func(predicate, v, k, collection) for k, v in collection.items())
    return any(_call_func(predicate, v, i, collection) for i, v in enumerate(collection))

def sort_by(collection, iteratees=None):
    if iteratees is None: iteratees = [lambda x: x]
    if isinstance(iteratees, Callable): iteratees = [iteratees]
    
    items = list(collection)
    for it in reversed(iteratees):
        items.sort(key=lambda x: it(x) if callable(it) else x)
    return items
