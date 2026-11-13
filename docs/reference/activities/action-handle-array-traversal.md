---
title: Action Handle Array Traversal
description: PSSv3.0/12.3.2 Action handle array traversal
---

# Action Handle Array Traversal

## Traversal Context
| Context                                   | Semantics                                                                     |
| :---------------------------------------- | :---------------------------------------------------------------------------- |
| [`parallel`](#traversal_parallel) | All array elements are scheduled for traversal in parallel.                   |
| [`schedule`](#traversal_schedule) | All array elements are scheduled for traversal independently.                 |
| [`select`](#traversal_select)     | One array element is randomly selected and traversed.                         |
| [`sequence`](#traversal_sequence) | All array elements are scheduled for traversal in sequence from `0` to `N-1`. |

## `parallel` {#traversal_parallel}
<!-- md:pssgen-unsupported -->

All array elements are scheduled for traversal in parallel.

## `schedule` {#traversal_schedule}
<!-- md:pssgen 1.0.0 -->

Both actions (i.e., sub with "Hello" and "World") in `schedule` block will be traversed in random order.
```sv linenums="1"
action top {
    activity {
        schedule {
            do sub with { str == "Hello"; };
            do sub with { str == "World"; };
        }
    }
}

action sub {
    rand string str;
    exec body ASM = """{{str}}""";
}
```

There are two possible results:
=== ""Hello" first"
    ```sv linenums="1"
    Hello
    World
    ```

=== ""World" first"
    ```sv linenums="1"
    World
    Hello
    ```

## `select` {#traversal_select}
<!-- md:pssgen 1.0.0 -->

Only one action in `select` block will be chosen and traversed.
```sv linenums="1"
action top {
    activity {
        select {
            do sub with { str == "Hello"; };
            do sub with { str == "World"; };
        }
    }
}

action sub {
    rand string str;
    exec body ASM = """{{str}}""";
}
```

There are two possible results:
=== ""Hello" chosen"
    ```sv linenums="1"
    Hello
    ```

=== ""World" chosen"
    ```sv linenums="1"
    World
    ```

## `sequence` {#traversal_sequence}
<!-- md:pssgen 1.0.0 -->

All array elements are scheduled for traversal in sequence from `0` to `N-1`.
