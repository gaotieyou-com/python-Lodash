"""
Function utility functions for Python Lodash
"""
import functools
import threading
import time
from typing import Callable, Any


def after(n: int, func: Callable) -> Callable:
    """Creates a function that is restricted to invoking func after it has been called count times."""
    count = [0]
    def wrapper(*args, **kwargs):
        count[0] += 1
        if count[0] >= n:
            return func(*args, **kwargs)
    return wrapper

def ary(func: Callable, n: int = None) -> Callable:
    """Creates a function that accepts up to n arguments, ignoring any additional arguments."""
    if n is None: n = func.__code__.co_argcount
    def wrapper(*args):
        return func(*args[:n])
    return wrapper

def before(n: int, func: Callable) -> Callable:
    """Creates a function that invokes func, with the this binding and arguments of the created function, while it's called fewer than n times."""
    count = [0]
    result = [None]
    def wrapper(*args, **kwargs):
        count[0] += 1
        if count[0] < n:
            result[0] = func(*args, **kwargs)
        return result[0]
    return wrapper

def bind(func: Callable, this_arg, *partials) -> Callable:
    """Creates a function that invokes func with the this binding of thisArg and partials prepended to the arguments it receives."""
    def wrapper(*args, **kwargs):
        return func(*partials, *args, **kwargs)
    return wrapper

def bind_key(object_: Any, key: str, *partials) -> Callable:
    """Creates a function that invokes the method at object[key] with partials prepended to the arguments it receives."""
    def wrapper(*args, **kwargs):
        method = getattr(object_, key)
        return method(*partials, *args, **kwargs)
    return wrapper

def curry(func: Callable, arity: int = None) -> Callable:
    """Creates a function that accepts arguments of func either by invoking func or by using partial application."""
    if arity is None: arity = func.__code__.co_argcount
    
    def curried(*args):
        if len(args) >= arity:
            return func(*args[:arity])
        return lambda *more: curried(*args, *more)
    return curried

def curry_right(func: Callable, arity: int = None) -> Callable:
    """This method is like _.curry except that arguments are applied to func regardless of the number of arguments it receives."""
    if arity is None: arity = func.__code__.co_argcount
    
    def curried(*args):
        if len(args) >= arity:
            return func(*args[:arity])
        return lambda *more: curried(*args, *more)
    return curried

def debounce(func: Callable, wait: int = 0, options: dict = None) -> Callable:
    """Creates a debounced function that delays invoking func until after wait milliseconds have elapsed since the last time the debounced function was invoked."""
    timer = [None]
    last_args = [None]
    last_kwargs = [None]
    result = [None]
    leading = options and options.get('leading', False)
    max_wait = options and options.get('maxWait')
    last_call_time = [0]
    
    def invoke():
        args, kwargs = last_args[0], last_kwargs[0]
        result[0] = func(*args, **kwargs)
        return result[0]
    
    def leading_edge():
        last_call_time[0] = time.time() * 1000
        timer[0] = None
        if leading: result[0] = invoke()
        return result[0]
    
    def remaining_wait():
        time_since_last = (time.time() * 1000) - last_call_time[0]
        return max(0, wait - time_since_last)
    
    def debounced(*args, **kwargs):
        last_args[0] = args
        last_kwargs[0] = kwargs
        is_invoking = leading and timer[0] is None
        if timer[0] is not None:
            timer[0].cancel()
        timer[0] = threading.Timer(remaining_wait() / 1000, invoke)
        timer[0].daemon = True
        timer[0].start()
        if is_invoking: result[0] = invoke()
        return result[0]
    
    def cancel():
        if timer[0] is not None:
            timer[0].cancel()
            timer[0] = None
    
    debounced.cancel = cancel
    return debounced

def defer(func: Callable, *args) -> int:
    """Invokes func after wait milliseconds. Any additional arguments are provided to func when it's invoked."""
    timer = threading.Timer(0.001, func, args)
    timer.daemon = True
    timer.start()
    return id(timer)

def delay(func: Callable, wait: int, *args) -> int:
    """Invokes func after wait milliseconds. Any additional arguments are provided to func when it's invoked."""
    timer = threading.Timer(wait / 1000, func, args)
    timer.daemon = True
    timer.start()
    return id(timer)

def flip(func: Callable) -> Callable:
    """Creates a function that invokes func with arguments reversed."""
    def wrapper(*args, **kwargs):
        return func(*reversed(args), **kwargs)
    return wrapper

def memoize(func: Callable, resolver=None) -> Callable:
    """Creates a function that memoizes the result of func."""
    cache = {}
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        key = resolver(*args) if resolver else args
        if key not in cache:
            cache[key] = func(*args, **kwargs)
        return cache[key]
    wrapper.cache = cache
    return wrapper

def negate(predicate: Callable) -> Callable:
    """Creates a function that negates the result of the predicate func."""
    def wrapper(*args, **kwargs):
        return not predicate(*args, **kwargs)
    return wrapper

def once(func: Callable) -> Callable:
    """Creates a function that is restricted to invoking func once. Repeat calls to the function return the value of the first invocation."""
    called = [False]
    result = [None]
    def wrapper(*args, **kwargs):
        if not called[0]:
            called[0] = True
            result[0] = func(*args, **kwargs)
        return result[0]
    return wrapper

def over_args(func: Callable, transforms=None) -> Callable:
    """Creates a function that invokes func with its arguments transformed."""
    if transforms is None: transforms = []
    def wrapper(*args):
        new_args = []
        for i, arg in enumerate(args):
            if i < len(transforms) and transforms[i] is not None:
                new_args.append(transforms[i](arg))
            else:
                new_args.append(arg)
        return func(*new_args)
    return wrapper

def partial(func: Callable, *partials) -> Callable:
    """Creates a function that invokes func with partials prepended to the arguments it receives."""
    def wrapper(*args, **kwargs):
        return func(*partials, *args, **kwargs)
    return wrapper

def partial_right(func: Callable, *partials) -> Callable:
    """This method is like _.partial except that partials are appended to the arguments it receives."""
    def wrapper(*args, **kwargs):
        return func(*args, *partials, **kwargs)
    return wrapper

def rearg(func: Callable, indexes) -> Callable:
    """Creates a function that invokes func with arguments arranged according to the specified indexes."""
    def wrapper(*args):
        new_args = [args[i] for i in indexes if i < len(args)]
        return func(*new_args)
    return wrapper

def rest(func: Callable, start: int = None) -> Callable:
    """Creates a function that invokes func with the this binding of the created function and an array of arguments much like Function#apply."""
    if start is None: start = func.__code__.co_argcount - 1
    def wrapper(*args):
        return func(*args[:start], args[start:])
    return wrapper

def spread(func: Callable, start: int = 0) -> Callable:
    """Creates a function that invokes func with the this binding of the create function and an array of arguments much like Function#apply."""
    def wrapper(args):
        return func(*args)
    return wrapper

def throttle(func: Callable, wait: int = 0, options: dict = None) -> Callable:
    """Creates a throttled function that only invokes func at most once per every wait milliseconds."""
    timer = [None]
    last_args = [None]
    last_kwargs = [None]
    result = [None]
    leading = options.get('leading', True) if options else True
    trailing = options.get('trailing', True) if options else True
    last_invoke_time = [0]
    
    def invoke():
        last_invoke_time[0] = time.time() * 1000
        args, kwargs = last_args[0], last_kwargs[0]
        result[0] = func(*args, **kwargs)
        return result[0]
    
    def remaining_wait():
        time_since_last = (time.time() * 1000) - last_invoke_time[0]
        return max(0, wait - time_since_last)
    
    def throttled(*args, **kwargs):
        last_args[0] = args
        last_kwargs[0] = kwargs
        is_invoking = leading and last_invoke_time[0] == 0
        if timer[0] is not None:
            timer[0].cancel()
        if is_invoking:
            result[0] = invoke()
        elif trailing:
            timer[0] = threading.Timer(remaining_wait() / 1000, invoke)
            timer[0].daemon = True
            timer[0].start()
        return result[0]
    
    def cancel():
        if timer[0] is not None:
            timer[0].cancel()
            timer[0] = None
    
    throttled.cancel = cancel
    return throttled

def unary(func: Callable) -> Callable:
    """Creates a function that accepts up to one argument, ignoring any additional arguments."""
    def wrapper(arg):
        return func(arg)
    return wrapper

def wrap(value: Any, wrapper=None) -> Callable:
    """Creates a function that provides value to the wrapper function as its first argument."""
    if wrapper is None: wrapper = lambda x: x
    def inner(*args, **kwargs):
        return wrapper(value, *args, **kwargs)
    return inner
