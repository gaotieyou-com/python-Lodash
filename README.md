# Python Lodash

JavaScript [Lodash](https://lodash.com/) 工具库的 Python 实现版本。本库提供了许多与 Lodash 相同的工具函数，并针对 Python 的语法和约定进行了适配。

⭐ 开源不易，如果觉得本项目对您的工作还是有帮助的话， 请帮忙在GitHub 点个⭐️Star
## 服务器
阿里云折扣场：<a href="https://www.aliyun.com/minisite/goods?userCode=qqbc2usq">点我进入</a>
，腾讯云秒杀场：<a href="https://cloud.tencent.com/act/cps/redirect?redirect=2446&cps_key=50f8a4cb23c2e06ea4eb495d47786825&from=console">点我进入</a>
## 安装

无需安装。只需将 `lodash` 目录复制到你的项目中即可导入使用。

## 使用方法

```python
from lodash import *

# 数组函数
chunk(['a', 'b', 'c', 'd'], 2)  # [['a', 'b'], ['c', 'd']]
compact([0, 1, False, 2, '', 3])  # [1, 2, 3]
flatten([1, [2, [3, [4]], 5]])  # [1, 2, [3, [4]], 5]
flatten_deep([1, [2, [3, [4]], 5]])  # [1, 2, 3, 4, 5]

# 集合函数
filter_([1, 2, 3, 4], lambda x: x > 2)  # [3, 4]
map_([1, 2, 3], lambda x: x * 2)  # [2, 4, 6]
reduce_([1, 2, 3], lambda acc, x: acc + x, 0)  # 6
find_([1, 2, 3, 4], lambda x: x > 2)  # 3

# 函数式编程
debounced = debounce(lambda: print("called"), 300)
throttled = throttle(lambda: print("called"), 300)
memoized = memoize(lambda x: x * x)

# 类型检查
is_array([1, 2, 3])  # True
is_object({'a': 1})  # True
clone_deep({'a': [1, 2]})  # 深拷贝
is_equal([1, 2], [1, 2])  # True

# 数学函数
add(10, 5)  # 15
ceil(4.006)  # 5
floor(4.006)  # 4
mean([1, 2, 3, 4])  # 2.5

# 数字函数
clamp(10, -5, 5)  # 5
in_range(3, 2, 4)  # True
random_(1, 10)  # 1到10之间的随机整数

# 对象函数
get({'a': {'b': 2}}, 'a.b')  # 2
set_({'a': {'b': 1}}, 'a.c', 3)  # {'a': {'b': 1, 'c': 3}}
pick({'a': 1, 'b': 2, 'c': 3}, ['a', 'c'])  # {'a': 1, 'c': 3}
omit({'a': 1, 'b': 2, 'c': 3}, ['a', 'c'])  # {'b': 2}

# 字符串函数
camel_case('Foo Bar')  # 'fooBar'
snake_case('Foo Bar')  # 'foo_bar'
kebab_case('Foo Bar')  # 'foo-bar'
capitalize('FRED')  # 'Fred'
trim('  abc  ')  # 'abc'

# 工具函数
identity(1)  # 1
noop()  # None
range_(5)  # [0, 1, 2, 3, 4]
unique_id('contact_')  # 'contact_XXXXXXXX'
```

## 已实现的函数

### 数组 (Array)
- `chunk`, `compact`, `concat`, `difference`, `differenceBy`, `differenceWith`
- `drop`, `dropRight`, `dropRightWhile`, `dropWhile`
- `fill`, `findIndex`, `findLastIndex`, `flatten`, `flattenDeep`, `flattenDepth`
- `fromPairs`, `head` (别名: `first`), `indexOf`, `initial`
- `intersection`, `intersectionBy`, `intersectionWith`
- `join`, `last`, `lastIndexOf`, `nth`
- `pull`, `pullAll`, `pullAllBy`, `pullAllWith`, `pullAt`, `remove`, `reverse`
- `sortedIndex`, `sortedIndexBy`, `sortedIndexOf`, `sortedLastIndex`
- `sortedLastIndexBy`, `sortedLastIndexOf`, `sortedUniq`, `sortedUniqBy`
- `tail`, `take`, `takeRight`, `takeRightWhile`, `takeWhile`
- `union`, `unionBy`, `unionWith`, `uniq`, `uniqBy`, `uniqWith`
- `unzip`, `unzipWith`, `without`, `xor`, `xorBy`, `xorWith`
- `zip`, `zipObject`, `zipObjectDeep`, `zipWith`

### 集合 (Collection)
- `countBy`, `each` (别名: `forEach`), `eachRight` (别名: `forEachRight`)
- `every`, `filter_`, `find_`, `findLast`
- `flatMap`, `flatMapDeep`, `flatMapDepth`
- `groupBy`, `includes`, `invokeMap`, `keyBy`
- `map_`, `orderBy`, `partition`, `reduce_`, `reduceRight`, `reject`
- `sample`, `sampleSize`, `shuffle`, `size`, `some`, `sortBy`

### 日期 (Date)
- `now`

### 函数 (Function)
- `after`, `ary`, `before`, `bind`, `bindKey`
- `curry`, `curryRight`, `debounce`, `defer`, `delay`
- `flip`, `memoize`, `negate`, `once`, `overArgs`
- `partial`, `partialRight`, `rearg`, `rest`, `spread`
- `throttle`, `unary`, `wrap`

### 类型检查 (Lang)
- `castArray`, `clone`, `cloneDeep`, `cloneDeepWith`, `cloneWith`
- `conformsTo`, `eq`, `gt`, `gte`
- `isArguments`, `isArray`, `isArrayBuffer`, `isArrayLike`, `isArrayLikeObject`
- `isBoolean`, `isBuffer`, `isDate`, `isElement`, `isEmpty`
- `isEqual`, `isEqualWith`, `isError`, `isFinite`, `isFunction`
- `isInteger`, `isLength`, `isMap`, `isMatch`, `isMatchWith`
- `isNaN`, `isNative`, `isNil`, `isNull`, `isNumber`
- `isObject`, `isObjectLike`, `isPlainObject`, `isRegExp`, `isSafeInteger`
- `isSet`, `isString`, `isSymbol`, `isTypedArray`, `isUndefined`
- `isWeakMap`, `isWeakSet`, `lt`, `lte`
- `toArray`, `toFinite`, `toInteger`, `toLength`, `toNumber`
- `toPlainObject`, `toSafeInteger`, `toString`

### 数学 (Math)
- `add`, `ceil`, `divide`, `floor`
- `max_`, `maxBy`, `mean`, `meanBy`
- `min_`, `minBy`, `multiply`, `round_`
- `subtract`, `sum_`, `sumBy`

### 数字 (Number)
- `clamp`, `inRange`, `random_`

### 对象 (Object)
- `assign` (别名: `assignIn`), `assignInWith`, `assignWith`
- `at`, `create`, `defaults`, `defaultsDeep`
- `toPairs` (别名: `entries`), `toPairsIn` (别名: `entriesIn`)
- `findKey`, `findLastKey`
- `forIn`, `forInRight`, `forOwn`, `forOwnRight`
- `functions`, `functionsIn`, `get`, `has`, `hasIn`
- `invert`, `invertBy`, `invoke`, `keys`, `keysIn`
- `mapKeys`, `mapValues`, `merge`, `mergeWith`
- `omit`, `omitBy`, `pick`, `pickBy`
- `result`, `set_`, `setWith`, `transform`, `unset`
- `update`, `updateWith`, `values`, `valuesIn`

### 字符串 (String)
- `camelCase`, `capitalize`, `deburr`, `endsWith`, `escape`
- `escapeRegExp`, `kebabCase`, `lowerCase`, `lowerFirst`
- `pad`, `padEnd`, `padStart`, `parseInt`, `repeat`, `replace`
- `snakeCase`, `split`, `startCase`, `startsWith`
- `template`, `toLower`, `toUpper`, `trim`, `trimEnd`, `trimStart`
- `truncate`, `unescape`, `upperCase`, `upperFirst`, `words`

### 工具 (Util)
- `attempt`, `bindAll`, `cond`, `conforms`, `constant`
- `defaultTo`, `flow`, `flowRight`, `identity`, `iteratee`
- `matches`, `matchesProperty`, `method`, `methodOf`
- `mixin`, `noop`, `nthArg`, `over`, `overEvery`, `overSome`
- `property_`, `propertyOf`, `range_`, `rangeRight`
- `stubArray`, `stubFalse`, `stubObject`, `stubString`, `stubTrue`
- `times`, `toPath`, `uniqueId`

## 与 JavaScript Lodash 的差异

1. **命名规范**: 部分函数使用 Python 命名规范（snake_case）而非 camelCase
2. **类型提示**: 使用 Python 类型提示以获得更好的 IDE 支持
3. **无链式调用**: 与 JavaScript 的 `_.chain()` 不同，Python 函数是独立的
4. **None vs undefined**: Python 使用 `None` 而非 `undefined`
5. **无原型链**: Python 对象没有原型链

## 许可证

MIT