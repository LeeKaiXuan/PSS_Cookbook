---
title: Map
description: LRM 3.1 §7.9.4 Maps
source: d9d559ff3f67
---

# Map {#map}
<!-- md:pssgen 2.2.0 -->

<a id="properties"></a>

用 key 找出 element。每個 key 只會出現一次，而且 key 沒有順序。

<a id="initialization-assignment"></a>

## 宣告 {#declarations}
<!-- md:pssgen 2.2.0 -->

先寫 key 的型別，再寫 element 的型別：

```sv linenums="1"
map<string, int> idsA;                    //  idsA : {}
map<string, int> idsB  = {"a": 1, "b": 2};
map<int, string> names = {1: "a", 2: "b"};
map<string, int> twice = {"a": 1, "a": 5};    //  twice: {"a": 5}
```

如果同一個 key 給了兩次，會使用最後一個 element。

<a id="map-operators"></a>

## Element `[]` {#index}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
map<string, int> ids = {"a": 1, "b": 2};

int num = ids["b"];        //  num: 2
ids["a"] = 9;              //  ids: {"a": 1, "b": 2} -> {"a": 9, "b": 2}
```

指定給新的 key，就會加入這個 key：

```sv linenums="1"
map<string, int> ids = {"a": 1};

ids["c"] = 3;                             //  ids: {"a": 1} -> {"a": 1, "c": 3}
```

???+ failure "不合法的 key"
    ```sv linenums="1"
    map<string, int> ids = {"a": 1};

    int numA = ids["z"];                  //  ILLEGAL (1)
    int numB = ids[1];                    //  ILLEGAL (2)
    ids["z"] += 1;                        //  ILLEGAL (1)
    ```

    1.  讀取時 key 必須存在。`+=` 也會讀取它。
    2.  key 的型別錯誤。

!!! info "PSSGen"
    v3.1.0 以前，讀取不存在的 key 會得到 element 型別的預設值，而且不會報錯。

## 檢查 key {#has-key}
<!-- md:pssgen 2.2.0 -->

`in` 不能直接用在 map，但可以用在 [`keys()`](#keys) 和 [`values()`](#values)：

```sv linenums="1"
map<string, int> ids = {"a": 1, "b": 2};
bool hasKey, hasVal;

hasKey = ("a" in ids.keys());             //  hasKey: false -> true
hasVal = (5 in ids.values());             //  hasVal: false
```

計算每個名字在 list 裡出現幾次：

```sv linenums="1"
list<string> names = {"a", "b", "a"};
map<string, int> count;

foreach (n : names) {
    if (n in count.keys()) { count[n] += 1; }
    else                   { count[n]  = 1; }
}                                         //  count: {} -> {"a": 2, "b": 1}
```

???+ failure "不合法的 in"
    ```sv linenums="1"
    map<string, int> ids = {"a": 1};
    bool hasKey;

    hasKey = ("a" in ids);                //  ILLEGAL (1)
    ```

    1.  請用 `ids.keys()`。

## 指定 `=` {#assignment}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
map<string, int> idsA = {"a": 1};
map<string, int> idsB;

idsB = idsA;                              //  idsB: {} -> {"a": 1}
idsA = {"c": 3, "d": 4};                  //  idsA: {"a": 1} -> {"c": 3, "d": 4}
```

<a id="inequality"></a>

## 比較 `==`、`!=` {#equality}
<!-- md:pssgen 2.2.0 -->

兩邊的 key 相同，而且每個 key 的 element 都相等時，兩個 map 才相等：

```sv linenums="1"
map<string, int> idsA = {"a": 1, "b": 2};
map<string, int> idsB = {"b": 2, "a": 1};
map<string, int> idsC = {"a": 1, "b": 9};
map<string, int> idsD = {"a": 1, "z": 2};
bool sameB, sameC, sameD;

sameB = (idsA == idsB);                   //  sameB: false -> true (1)
sameC = (idsA == idsC);                   //  sameC: false (2)
sameD = (idsA == idsD);                   //  sameD: false (3)
```

1.  順序沒有影響。
2.  `"b"` 的 element 不同。
3.  key 不同。

## `foreach` {#foreach}
<!-- md:pssgen 2.2.0 -->

可以取得 element、key，或兩者都要。順序沒有定義。

```sv linenums="1"
map<string, int> ids = {"a": 1, "b": 2};
int sumA, sumB, sumC;

foreach (e : ids)    { sumA += e; }           //  sumA: 0 -> 3
foreach (ids[k])     { sumB += ids[k]; }      //  sumB: 0 -> 3
foreach (e : ids[k]) {
    if (k != "a") { sumC += e; }              //  sumC: 0 -> 2
}
```

---

<a id="map-methods"></a>

## `int size()` {#size}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
map<string, int> ids = {"a": 1, "b": 2};

int num = ids.size();                     //  num: 2
```

## `void insert(K key, T element)` {#insert}
<!-- md:pssgen 2.2.0 -->

加入 key；如果 key 已經存在，就取代它的 element。效果和 `ids[key] = element` 相同：

```sv linenums="1"
map<string, int> ids = {"a": 1};

ids.insert("b", 2);        //  ids: {"a": 1} -> {"a": 1, "b": 2}
ids.insert("a", 9);        //  ids: {"a": 1, "b": 2} -> {"a": 9, "b": 2}
```

???+ failure "不合法的 insert"
    ```sv linenums="1"
    map<string, int> ids;

    ids.insert("b", "2");                 //  ILLEGAL (1)
    ids.insert(5, 5);                     //  ILLEGAL (2)
    ```

    1.  element 的型別錯誤。
    2.  key 的型別錯誤。

## `T delete(K key)` {#delete}
<!-- md:pssgen 2.2.0 -->

移除 key，並回傳它的 element：

```sv linenums="1"
map<string, int> ids = {"a": 1, "b": 2};

int num = ids.delete("a");    //  num: 1, ids: {"a": 1, "b": 2} -> {"b": 2}
(void) ids.delete("b");       //  ids: {"b": 2} -> {}
```

???+ failure "不合法的 delete"
    ```sv linenums="1"
    map<string, int> ids = {"a": 1};

    (void) ids.delete("z");               //  ILLEGAL (1)
    ```

    1.  key 必須存在。

## `void clear()` {#clear}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
map<string, int> ids = {"a": 1, "b": 2};

ids.clear();                              //  ids: {"a": 1, "b": 2} -> {}
```

## `set<K> keys()` {#keys}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
map<string, int> ids = {"a": 1, "b": 2};

set<string> names = ids.keys();           //  names: {"a", "b"}
```

## `list<T> values()` {#values}
<!-- md:pssgen 2.2.0 -->

順序沒有定義：

```sv linenums="1"
map<string, int> ids = {"a": 1, "b": 2};

list<int> nums = ids.values();            //  nums: {1, 2} or {2, 1}
```

---

## Key 和 element 的型別 {#element-types}

key 和 element 可以是純量、struct 或另一個 [collection](index.md#collections-nested)。

!!! Success "PSSGen：支援的 key 和 element 型別"
    - <!-- md:pssgen 2.2.0 --> `bit`, `int`, `string`
    - <!-- md:pssgen 3.0.0 --> `bool`；`struct` 只能當 element
    - <!-- md:pssgen 3.1.0 --> `enum`、collection

!!! Failure "<!-- md:pssgen-unsupported -->"
    - `float32`, `float64`, `chandle`
    - 用 `struct` 當 key
    - 比較 element 是 `struct` 的兩個 map
