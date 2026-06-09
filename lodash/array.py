"""
Array utility functions for Python Lodash
"""
from typing import List, Any, Callable, Optional
import bisect


def chunk(array: list, size: int = 1) -> list:
    if not array: return []
    if size <= 0: size = 1
    return [array[i:i + size] for i in range(0, len(array), size)]

def compact(array: list) -> list:
    return [x for x in array if x]

def concat(*args) -> list:
    result = []
    for arg in args:
        if isinstance(arg, list):
            result.extend(arg)
        else:
            result.append(arg)
    return result

def difference(array: list, *args) -> list:
    exclude = set()
    for arg in args:
        exclude.update(arg) if isinstance(arg, list) else exclude.add(arg)
    return [x for x in array if x not in exclude]

def difference_by(array: list, *args, iteratee=None) -> list:
    if args and callable(args[-1]):
        iteratee = args[-1]
        args = args[:-1]
    exclude = set()
    for arg in args:
        items = arg if isinstance(arg, list) else [arg]
        for item in items:
            exclude.add(iteratee(item) if iteratee else item)
    return [x for x in array if (iteratee(x) if iteratee else x) not in exclude]

def difference_with(array: list, *args, comparator=None) -> list:
    if args and callable(args[-1]):
        comparator = args[-1]
        args = args[:-1]
    others = []
    for arg in args:
        others.extend(arg) if isinstance(arg, list) else others.append(arg)
    def is_excluded(item):
        for o in others:
            if (comparator(item, o) if comparator else item == o):
                return True
        return False
    return [x for x in array if not is_excluded(x)]

def drop(array: list, n: int = 1) -> list:
    return array[n:] if array else []

def drop_right(array: list, n: int = 1) -> list:
    if not array or n == 0: return list(array) if array else []
    return array[:-n]

def drop_right_while(array: list, predicate: Callable) -> list:
    if not array: return []
    result = list(array)
    while result and predicate(result[-1]):
        result.pop()
    return result

def drop_while(array: list, predicate: Callable) -> list:
    if not array: return []
    i = 0
    while i < len(array) and predicate(array[i]):
        i += 1
    return array[i:]

def fill(array: list, value: Any, start: int = 0, end=None) -> list:
    if not array: return []
    result = list(array)
    if end is None: end = len(result)
    for i in range(start, min(end, len(result))):
        result[i] = value
    return result

def find_index(array: list, predicate: Callable, from_index: int = 0) -> int:
    for i in range(from_index, len(array)):
        if predicate(array[i]): return i
    return -1

def find_last_index(array: list, predicate: Callable, from_index=None) -> int:
    if from_index is None: from_index = len(array) - 1
    for i in range(from_index, -1, -1):
        if predicate(array[i]): return i
    return -1

def flatten(array: list) -> list:
    result = []
    for item in array:
        result.extend(item) if isinstance(item, list) else result.append(item)
    return result

def flatten_deep(array: list) -> list:
    result = []
    for item in array:
        result.extend(flatten_deep(item)) if isinstance(item, list) else result.append(item)
    return result

def flatten_depth(array: list, depth: int = 1) -> list:
    if depth <= 0: return list(array)
    result = []
    for item in array:
        result.extend(flatten_depth(item, depth - 1)) if isinstance(item, list) else result.append(item)
    return result

def from_pairs(pairs: list) -> dict:
    return dict(pairs)

def head(array: list):
    return array[0] if array else None

first = head

def index_of(array: list, value: Any, from_index: int = 0) -> int:
    try: return array.index(value, from_index)
    except ValueError: return -1

def initial(array: list) -> list:
    return array[:-1] if array else []

def intersection(*args) -> list:
    if not args: return []
    result = set(args[0])
    for arg in args[1:]:
        result.intersection_update(set(arg))
    return [x for x in args[0] if x in result]

def intersection_by(*args, iteratee=None) -> list:
    if args and callable(args[-1]):
        iteratee = args[-1]
        args = args[:-1]
    if not args: return []
    first_map = {}
    for item in args[0]:
        key = iteratee(item) if iteratee else item
        if key not in first_map: first_map[key] = item
    result_keys = set(first_map.keys())
    for arg in args[1:]:
        arg_keys = {iteratee(x) if iteratee else x for x in arg}
        result_keys.intersection_update(arg_keys)
    return [first_map[iteratee(x) if iteratee else x] for x in args[0] if (iteratee(x) if iteratee else x) in result_keys]

def intersection_with(*args, comparator=None) -> list:
    if args and callable(args[-1]):
        comparator = args[-1]
        args = args[:-1]
    if not args: return []
    result = []
    for item in args[0]:
        if all(any((comparator(item, o) if comparator else item == o) for o in arg) for arg in args[1:]):
            result.append(item)
    return result

def join(array: list, separator: str = ',') -> str:
    return separator.join(str(x) for x in array)

def last(array: list):
    return array[-1] if array else None

def last_index_of(array: list, value: Any, from_index=None) -> int:
    if from_index is None: from_index = len(array) - 1
    for i in range(from_index, -1, -1):
        if array[i] == value: return i
    return -1

def nth(array: list, n: int = 0):
    if not array: return None
    try: return array[n]
    except IndexError: return None

def pull(array: list, *args) -> list:
    return [x for x in array if x not in set(args)]

def pull_all(array: list, values: list) -> list:
    return [x for x in array if x not in set(values)]

def pull_all_by(array: list, values: list, iteratee=None) -> list:
    remove_set = {iteratee(v) if iteratee else v for v in values}
    return [x for x in array if (iteratee(x) if iteratee else x) not in remove_set]

def pull_all_with(array: list, values: list, comparator=None) -> list:
    def should_keep(item):
        return not any((comparator(item, v) if comparator else item == v) for v in values)
    return [x for x in array if should_keep(x)]

def pull_at(array: list, *args) -> list:
    indexes = sorted(args, reverse=True)
    removed = []
    for i in indexes:
        if 0 <= i < len(array):
            removed.append(array.pop(i))
    return list(reversed(removed))

def remove(array: list, predicate: Callable) -> list:
    removed = [x for x in array if predicate(x)]
    array[:] = [x for x in array if not predicate(x)]
    return removed

def reverse(array: list) -> list:
    return list(reversed(array))

def slice_(array: list, start: int = 0, end=None) -> list:
    return array[start:end]

def sorted_index(array: list, value) -> int:
    return bisect.bisect_left(array, value)

def sorted_index_by(array: list, value, iteratee=None) -> int:
    transformed = [iteratee(x) if iteratee else x for x in array]
    return bisect.bisect_left(transformed, iteratee(value) if iteratee else value)

def sorted_index_of(array: list, value) -> int:
    i = bisect.bisect_left(array, value)
    return i if i < len(array) and array[i] == value else -1

def sorted_last_index(array: list, value) -> int:
    return bisect.bisect_right(array, value)

def sorted_last_index_by(array: list, value, iteratee=None) -> int:
    transformed = [iteratee(x) if iteratee else x for x in array]
    return bisect.bisect_right(transformed, iteratee(value) if iteratee else value)

def sorted_last_index_of(array: list, value) -> int:
    i = bisect.bisect_right(array, value)
    return i - 1 if i > 0 and array[i - 1] == value else -1

def sorted_uniq(array: list) -> list:
    if not array: return []
    result = [array[0]]
    for i in range(1, len(array)):
        if array[i] != array[i - 1]: result.append(array[i])
    return result

def sorted_uniq_by(array: list, iteratee=None) -> list:
    if not array: return []
    result = [array[0]]
    last_val = iteratee(array[0]) if iteratee else array[0]
    for i in range(1, len(array)):
        cur = iteratee(array[i]) if iteratee else array[i]
        if cur != last_val:
            result.append(array[i])
            last_val = cur
    return result

def tail(array: list) -> list:
    return array[1:] if array else []

def take(array: list, n: int = 1) -> list:
    return array[:n]

def take_right(array: list, n: int = 1) -> list:
    if not array: return []
    return array[-n:] if n < len(array) else list(array)

def take_right_while(array: list, predicate: Callable) -> list:
    if not array: return []
    result = []
    for i in range(len(array) - 1, -1, -1):
        if predicate(array[i]):
            result.insert(0, array[i])
        else:
            break
    return result

def take_while(array: list, predicate: Callable) -> list:
    result = []
    for item in array:
        if predicate(item): result.append(item)
        else: break
    return result

def union(*args) -> list:
    seen = set()
    result = []
    for arg in args:
        for item in arg:
            if item not in seen:
                seen.add(item)
                result.append(item)
    return result

def union_by(*args, iteratee=None) -> list:
    if args and callable(args[-1]):
        iteratee = args[-1]
        args = args[:-1]
    seen = set()
    result = []
    for arg in args:
        for item in arg:
            key = iteratee(item) if iteratee else item
            if key not in seen:
                seen.add(key)
                result.append(item)
    return result

def union_with(*args, comparator=None) -> list:
    if args and callable(args[-1]):
        comparator = args[-1]
        args = args[:-1]
    result = []
    for arg in args:
        for item in arg:
            if not any((comparator(item, r) if comparator else item == r) for r in result):
                result.append(item)
    return result

def uniq(array: list) -> list:
    seen = set()
    result = []
    for item in array:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

def uniq_by(array: list, iteratee=None) -> list:
    seen = set()
    result = []
    for item in array:
        key = iteratee(item) if iteratee else item
        if key not in seen:
            seen.add(key)
            result.append(item)
    return result

def uniq_with(array: list, comparator=None) -> list:
    result = []
    for item in array:
        if not any((comparator(item, r) if comparator else item == r) for r in result):
            result.append(item)
    return result

def unzip(array: list) -> list:
    if not array: return []
    max_len = max(len(x) for x in array)
    return [[row[i] for row in array if i < len(row)] for i in range(max_len)]

def unzip_with(array: list, iteratee=None) -> list:
    unzipped = unzip(array)
    if iteratee:
        return [iteratee(*group) for group in unzipped]
    return unzipped

def without(array: list, *args) -> list:
    return [x for x in array if x not in set(args)]

def xor(*args) -> list:
    from collections import Counter
    counts = Counter()
    for arg in args:
        counts.update(set(arg))
    return [k for k, v in counts.items() if v == 1]

def xor_by(*args, iteratee=None) -> list:
    if args and callable(args[-1]):
        iteratee = args[-1]
        args = args[:-1]
    from collections import Counter
    counts = Counter()
    key_map = {}
    for arg in args:
        for item in arg:
            key = iteratee(item) if iteratee else item
            counts[key] += 1
            if key not in key_map: key_map[key] = item
    return [key_map[k] for k, v in counts.items() if v == 1]

def xor_with(*args, comparator=None) -> list:
    if args and callable(args[-1]):
        comparator = args[-1]
        args = args[:-1]
    result = []
    for arg in args:
        for item in arg:
            found_idx = None
            for idx, r in enumerate(result):
                if comparator(item, r) if comparator else item == r:
                    found_idx = idx
                    break
            if found_idx is not None:
                result.pop(found_idx)
            else:
                result.append(item)
    return result

def zip_(*args) -> list:
    return [list(row) for row in zip(*args)]

def zip_object(props: list, values: list = None) -> dict:
    if values is None: values = []
    return {props[i]: values[i] if i < len(values) else None for i in range(len(props))}

def zip_object_deep(props: list, values: list = None) -> dict:
    if values is None: values = []
    result = {}
    for i, path in enumerate(props):
        value = values[i] if i < len(values) else None
        parts = str(path).replace('[', '.').replace(']', '').split('.')
        obj = result
        for j, part in enumerate(parts[:-1]):
            if part not in obj:
                obj[part] = {}
            obj = obj[part]
        obj[parts[-1]] = value
    return result

def zip_with(*args, iteratee=None) -> list:
    if args and callable(args[-1]):
        iteratee = args[-1]
        args = args[:-1]
    zipped = zip_(*args)
    if iteratee:
        return [iteratee(*group) for group in zipped]
    return zipped
