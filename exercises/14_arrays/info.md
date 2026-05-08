# Exercise 14 – Arrays

## Concept
An array stores multiple values of the same type in contiguous memory:

```cpp
int scores[3] = {90, 85, 78};
//               [0] [1] [2]   ← zero-indexed!

scores[0]  // 90
scores[2]  // 78 (last element)
```

**Common mistakes:**
- Using index `1` instead of `0` for the first element
- Using index `n` for an array of size `n` (valid indices are `0` to `n-1`)

## Task
Fix the two index bugs so the output is:
```
First: 10
Last: 50
Total: 150
```

## Hint
- First element is at index `0`
- Last element of a 5-element array is at index `4`
