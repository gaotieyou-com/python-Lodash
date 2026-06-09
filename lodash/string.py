"""
String utility functions for Python Lodash
"""
import re
import html
import math
from typing import Optional


def camel_case(string):
    """Converts string to camel case."""
    if not string: return ''
    words = _words(string)
    if not words: return ''
    return words[0].lower() + ''.join(w.capitalize() for w in words[1:])

def capitalize(string):
    """Converts the first character of string to upper case and the remaining to lower case."""
    if not string: return ''
    return string[0].upper() + string[1:].lower()

def deburr(string):
    """Deburrs string by converting latin-1 supplementary letters to basic latin letters."""
    if not string: return ''
    # Simple implementation - remove diacritics
    import unicodedata
    nfkd = unicodedata.normalize('NFKD', string)
    return ''.join(c for c in nfkd if not unicodedata.combining(c))

def ends_with(string, target, position=None):
    """Checks if string ends with the given target string."""
    if not string: return False
    if position is None: position = len(string)
    return string[:position].endswith(target)

def escape(string):
    """Converts the characters "&", "<", ">", '"', "'", and "`" in string to their corresponding HTML entities."""
    if not string: return ''
    return html.escape(string)

def escape_reg_exp(string):
    """Escapes the RegExp special characters "^", "$", "\\", ".", "*", "+", "?", "(", ")", "[", "]", "{", "}", and "|" in string."""
    if not string: return ''
    return re.escape(string)

def kebab_case(string):
    """Converts string to kebab case."""
    if not string: return ''
    words = _words(string)
    return '-'.join(w.lower() for w in words)

def lower_case(string):
    """Converts string, as space separated words, to lower case."""
    if not string: return ''
    words = _words(string)
    return ' '.join(w.lower() for w in words)

def lower_first(string):
    """Converts the first character of string to lower case."""
    if not string: return ''
    return string[0].lower() + string[1:]

def pad(string, length=0, chars=' '):
    """Pads string on the left and right sides if it's shorter than length."""
    if not string: return chars * length
    if len(string) >= length: return string
    pad_length = length - len(string)
    left_pad = pad_length // 2
    right_pad = pad_length - left_pad
    return (chars * left_pad)[:left_pad] + string + (chars * right_pad)[:right_pad]

def pad_end(string, length=0, chars=' '):
    """Pads string on the right side if it's shorter than length."""
    if not string: return chars * length
    if len(string) >= length: return string
    return string + (chars * (length - len(string)))[:length - len(string)]

def pad_start(string, length=0, chars=' '):
    """Pads string on the left side if it's shorter than length."""
    if not string: return chars * length
    if len(string) >= length: return string
    return (chars * (length - len(string)))[:length - len(string)] + string

def parse_int(string, radix=10):
    """Converts string to an integer of the specified radix."""
    try:
        return int(string, radix)
    except (ValueError, TypeError):
        return 0

def repeat(string, n=1):
    """Repeats the given string n times."""
    if not string: return ''
    return string * n

def replace(string, pattern, replacement):
    """Replaces matches for pattern in string with replacement."""
    if not string: return ''
    if isinstance(pattern, str):
        return string.replace(pattern, replacement)
    return re.sub(pattern, replacement, string)

def snake_case(string):
    """Converts string to snake case."""
    if not string: return ''
    words = _words(string)
    return '_'.join(w.lower() for w in words)

def split(string, separator, limit=None):
    """Splits string by separator."""
    if not string: return []
    result = string.split(separator)
    if limit is not None:
        result = result[:limit]
    return result

def start_case(string):
    """Converts string to start case."""
    if not string: return ''
    words = _words(string)
    return ' '.join(w.capitalize() for w in words)

def starts_with(string, target, position=0):
    """Checks if string starts with the given target string."""
    if not string: return False
    return string[position:].startswith(target)

def template(string, options=None):
    """Creates a compiled template function that can interpolate data properties."""
    if options is None: options = {}
    interpolate = options.get('interpolate', r'\$\{([^}]+)\}')
    
    def compiled(data=None):
        if data is None: data = {}
        def replacer(match):
            key = match.group(1).strip()
            return str(data.get(key, ''))
        return re.sub(interpolate, replacer, string)
    
    return compiled

def to_lower(string):
    """Converts string to lower case."""
    if not string: return ''
    return string.lower()

def to_upper(string):
    """Converts string to upper case."""
    if not string: return ''
    return string.upper()

def trim(string, chars=None):
    """Removes leading and trailing whitespace or specified characters from string."""
    if not string: return ''
    if chars is None:
        return string.strip()
    return string.strip(chars)

def trim_end(string, chars=None):
    """Removes trailing whitespace or specified characters from string."""
    if not string: return ''
    if chars is None:
        return string.rstrip()
    return string.rstrip(chars)

def trim_start(string, chars=None):
    """Removes leading whitespace or specified characters from string."""
    if not string: return ''
    if chars is None:
        return string.lstrip()
    return string.lstrip(chars)

def truncate(string, options=None):
    """Truncates string if it's longer than the given maximum string length."""
    if not string: return ''
    if options is None: options = {}
    length = options.get('length', 30)
    omission = options.get('omission', '...')
    separator = options.get('separator')
    
    if len(string) <= length: return string
    
    if separator:
        truncated = string[:length - len(omission)]
        last_sep = truncated.rfind(separator)
        if last_sep > 0:
            truncated = truncated[:last_sep]
    else:
        truncated = string[:length - len(omission)]
    
    return truncated + omission

def unescape(string):
    """The inverse of _.escape; this method converts the HTML entities &amp;, &lt;, &gt;, &quot;, &#39;, and &#96; in string to their corresponding characters."""
    if not string: return ''
    return html.unescape(string)

def upper_case(string):
    """Converts string, as space separated words, to upper case."""
    if not string: return ''
    words = _words(string)
    return ' '.join(w.upper() for w in words)

def upper_first(string):
    """Converts the first character of string to upper case."""
    if not string: return ''
    return string[0].upper() + string[1:]

def words(string, pattern=None):
    """Splits string into an array of its words."""
    return _words(string)


def _words(string):
    """Internal helper to split string into words."""
    if not string: return []
    # Split on word boundaries
    words = re.findall(r'[A-Z]?[a-z]+|[A-Z]+(?=[A-Z]|$)|\d+', string)
    return [w for w in words if w]
