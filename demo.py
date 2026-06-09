"""
Demo file showcasing Python Lodash utility functions
"""
from lodash import *

print("=" * 60)
print("Python Lodash Demo")
print("=" * 60)

# ============================================
# Array Functions
# ============================================
print("\n--- Array Functions ---")

# chunk - Split array into groups
print("chunk(['a', 'b', 'c', 'd'], 2):", chunk(['a', 'b', 'c', 'd'], 2))

# compact - Remove falsy values
print("compact([0, 1, False, 2, '', 3]):", compact([0, 1, False, 2, '', 3]))

# concat - Concatenate arrays
print("concat([1], 2, [3], [[4]]):", concat([1], 2, [3], [[4]]))

# difference - Find values not in other arrays
print("difference([2, 1], [2, 3]):", difference([2, 1], [2, 3]))

# drop - Remove n elements from beginning
print("drop([1, 2, 3], 2):", drop([1, 2, 3], 2))

# drop_right - Remove n elements from end
print("drop_right([1, 2, 3], 2):", drop_right([1, 2, 3], 2))

# flatten - Flatten array one level
print("flatten([1, [2, [3, [4]], 5]]):", flatten([1, [2, [3, [4]], 5]]))

# flatten_deep - Flatten array recursively
print("flatten_deep([1, [2, [3, [4]], 5]]):", flatten_deep([1, [2, [3, [4]], 5]]))

# head - Get first element
print("head([1, 2, 3]):", head([1, 2, 3]))

# last - Get last element
print("last([1, 2, 3]):", last([1, 2, 3]))

# intersection - Find common values
print("intersection([2, 1], [2, 3]):", intersection([2, 1], [2, 3]))

# uniq - Remove duplicates
print("uniq([2, 1, 2]):", uniq([2, 1, 2]))

# without - Remove specific values
print("without([2, 1, 2, 3], 1, 2):", without([2, 1, 2, 3], 1, 2))

# zip - Combine arrays
print("zip(['a', 'b'], [1, 2], [True, False]):", zip_(['a', 'b'], [1, 2], [True, False]))

# ============================================
# Collection Functions
# ============================================
print("\n--- Collection Functions ---")

# filter_ - Filter collection
print("filter_([1, 2, 3, 4], lambda x: x > 2):", filter_([1, 2, 3, 4], lambda x: x > 2))

# map_ - Transform collection
print("map_([1, 2, 3], lambda x: x * 2):", map_([1, 2, 3], lambda x: x * 2))

# find_ - Find first matching element
print("find_([1, 2, 3, 4], lambda x: x > 2):", find_([1, 2, 3, 4], lambda x: x > 2))

# reduce_ - Reduce collection
print("reduce_([1, 2, 3], lambda acc, x: acc + x, 0):", reduce_([1, 2, 3], lambda acc, x: acc + x, 0))

# group_by - Group by criterion
print("group_by([6.1, 4.2, 6.3], lambda x: round(x)):", group_by([6.1, 4.2, 6.3], lambda x: round(x)))

# count_by - Count by criterion
print("count_by([6, 4, 6], lambda x: 'even' if x % 2 == 0 else 'odd'):",
      count_by([6, 4, 6], lambda x: 'even' if x % 2 == 0 else 'odd'))

# every - Check if all elements match
print("every([True, 1, None, 'yes']):", every([True, 1, None, 'yes']))

# some - Check if any element matches
print("some([None, 0, False, 1]):", some([None, 0, False, 1]))

# shuffle - Random shuffle
print("shuffle([1, 2, 3, 4, 5]):", shuffle([1, 2, 3, 4, 5]))

# sample_size - Get random samples
print("sample_size([1, 2, 3, 4, 5], 3):", sample_size([1, 2, 3, 4, 5], 3))

# ============================================
# Function Functions
# ============================================
print("\n--- Function Functions ---")

# memoize - Cache function results
call_count = [0]
def expensive_fn(x):
    call_count[0] += 1
    return x * x

memoized = memoize(expensive_fn)
print("memoized(4):", memoized(4))
print("memoized(4):", memoized(4))  # Returns cached result
print("Function called", call_count[0], "time(s)")

# once - Call function only once
once_fn = once(lambda: "I was called!")
print("once():", once_fn())
print("once():", once_fn())  # Returns same result

# negate - Negate predicate
is_even = lambda x: x % 2 == 0
is_odd = negate(is_even)
print("negate(is_even)(3):", is_odd(3))

# curry - Partial application
add_three = lambda a, b, c: a + b + c
curried = curry(add_three)
print("curry(add_three)(1)(2)(3):", curried(1)(2)(3))

# ============================================
# Lang Functions
# ============================================
print("\n--- Lang Functions ---")

# Type checks
print("is_array([1, 2, 3]):", is_array([1, 2, 3]))
print("is_object({'a': 1}):", is_object({'a': 1}))
print("is_string('hello'):", is_string('hello'))
print("is_number(42):", is_number(42))
print("is_boolean(True):", is_boolean(True))
print("is_nil(None):", is_nil(None))
print("is_empty([]):", is_empty([]))
print("is_empty({}):", is_empty({}))

# clone - Shallow copy
original = {'a': [1, 2], 'b': 3}
cloned = clone(original)
print("clone:", cloned)

# clone_deep - Deep copy
deep_original = {'a': [1, 2], 'b': {'c': 3}}
deep_cloned = clone_deep(deep_original)
print("clone_deep:", deep_cloned)

# is_equal - Deep comparison
print("is_equal([1, 2], [1, 2]):", is_equal([1, 2], [1, 2]))
print("is_equal({'a': 1}, {'a': 1}):", is_equal({'a': 1}, {'a': 1}))

# to_number / to_integer
print("to_number('42.5'):", to_number('42.5'))
print("to_integer('42.5'):", to_integer('42.5'))

# ============================================
# Math Functions
# ============================================
print("\n--- Math Functions ---")

print("add(10, 5):", add(10, 5))
print("subtract(10, 5):", subtract(10, 5))
print("multiply(10, 5):", multiply(10, 5))
print("divide(10, 5):", divide(10, 5))
print("ceil(4.006):", ceil(4.006))
print("floor(4.006):", floor(4.006))
print("round_(4.006, 2):", round_(4.006, 2))
print("max_([1, 2, 3]):", max_([1, 2, 3]))
print("min_([1, 2, 3]):", min_([1, 2, 3]))
print("mean([1, 2, 3, 4]):", mean([1, 2, 3, 4]))
print("sum_([1, 2, 3, 4]):", sum_([1, 2, 3, 4]))

# ============================================
# Number Functions
# ============================================
print("\n--- Number Functions ---")

print("clamp(10, -5, 5):", clamp(10, -5, 5))
print("clamp(-10, -5, 5):", clamp(-10, -5, 5))
print("in_range(3, 2, 4):", in_range(3, 2, 4))
print("in_range(1, 2, 4):", in_range(1, 2, 4))
print("random_(1, 10):", random_(1, 10))
print("random_(0, 1, floating=True):", random_(0, 1, floating=True))

# ============================================
# Object Functions
# ============================================
print("\n--- Object Functions ---")

# get - Get nested value
obj = {'a': {'b': {'c': 3}}}
print("get({'a': {'b': {'c': 3}}}, 'a.b.c'):", get(obj, 'a.b.c'))
print("get({'a': {'b': 2}}, 'a.c', 'default'):", get({'a': {'b': 2}}, 'a.c', 'default'))

# set_ - Set nested value
obj2 = {}
set_(obj2, 'a.b.c', 3)
print("set_({}, 'a.b.c', 3):", obj2)

# has - Check property existence
print("has({'a': 1}, 'a'):", has({'a': 1}, 'a'))
print("has({'a': 1}, 'b'):", has({'a': 1}, 'b'))

# pick / omit
obj3 = {'a': 1, 'b': 2, 'c': 3, 'd': 4}
print("pick({'a': 1, 'b': 2, 'c': 3, 'd': 4}, ['a', 'c']):", pick(obj3, ['a', 'c']))
print("omit({'a': 1, 'b': 2, 'c': 3, 'd': 4}, ['b', 'd']):", omit(obj3, ['b', 'd']))

# merge
print("merge({'a': 1}, {'b': 2}, {'c': 3}):", merge({'a': 1}, {'b': 2}, {'c': 3}))

# keys / values
print("keys({'a': 1, 'b': 2}):", keys({'a': 1, 'b': 2}))
print("values({'a': 1, 'b': 2}):", values({'a': 1, 'b': 2}))

# map_values / map_keys
print("map_values({'a': 1, 'b': 2}, lambda x: x * 2):", map_values({'a': 1, 'b': 2}, lambda x: x * 2))

# ============================================
# String Functions
# ============================================
print("\n--- String Functions ---")

print("camel_case('Foo Bar Baz'):", camel_case('Foo Bar Baz'))
print("snake_case('Foo Bar Baz'):", snake_case('Foo Bar Baz'))
print("kebab_case('Foo Bar Baz'):", kebab_case('Foo Bar Baz'))
print("start_case('foo bar baz'):", start_case('foo bar baz'))
print("capitalize('FRED'):", capitalize('FRED'))
print("upper_first('fred'):", upper_first('fred'))
print("lower_first('FRED'):", lower_first('FRED'))

print("trim('  abc  '):", trim('  abc  '))
print("trim_start('  abc  '):", trim_start('  abc  '))
print("trim_end('  abc  '):", trim_end('  abc  '))

print("pad('abc', 8, '_'):", pad('abc', 8, '_'))
print("pad_start('abc', 8, '_'):", pad_start('abc', 8, '_'))
print("pad_end('abc', 8, '_'):", pad_end('abc', 8, '_'))

print("repeat('abc', 3):", repeat('abc', 3))
print("replace('Hello World', 'World', 'Python'):", replace('Hello World', 'World', 'Python'))

print("split('a-b-c', '-'):", split('a-b-c', '-'))
print("startsWith('abc', 'a'):", starts_with('abc', 'a'))
print("endsWith('abc', 'c'):", ends_with('abc', 'c'))

print("escape('<script>alert(\"xss\")</script>'):", escape('<script>alert("xss")</script>'))

# ============================================
# Util Functions
# ============================================
print("\n--- Util Functions ---")

print("identity(42):", identity(42))
print("noop():", noop())
print("constant(42)():", constant(42)())

# range_
print("range_(5):", range_(5))
print("range_(1, 5):", range_(1, 5))
print("range_(0, 20, 5):", range_(0, 20, 5))
print("range_right(5):", range_right(5))

# unique_id
print("unique_id('user_'):", unique_id('user_'))
print("unique_id('item_'):", unique_id('item_'))

# times
print("times(5, lambda i: i * i):", times(5, lambda i: i * i))

# attempt
print("attempt(lambda: 1/0):", attempt(lambda: 1/0))

# default_to
print("default_to(None, 'default'):", default_to(None, 'default'))
print("default_to(42, 'default'):", default_to(42, 'default'))

# flow
add_one = lambda x: x + 1
double = lambda x: x * 2
square = lambda x: x * x
pipeline = flow([add_one, double, square])
print("flow([add_one, double, square])(3):", pipeline(3))

print("\n" + "=" * 60)
print("Demo Complete!")
print("=" * 60)