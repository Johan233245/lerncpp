# Exercise 07 – Comparison & Logical Operators

## Concept
Comparisons return `bool` values (`true` or `false`).

```cpp
int x = 5;
x == 5   // true
x != 3   // true
x < 10   // true
x > 10   // false
x >= 5   // true
x <= 4   // false
```

Logical operators let you combine conditions:
```cpp
(x > 0 && x < 10)  // true if x is between 1 and 9
(x < 0 || x > 100) // true if x is negative OR greater than 100
!true               // false
```

## Task
Replace each `???` with the correct operator to match the expected output:
```
5 == 5: true
5 != 3: true
3 < 5: true
5 > 8: false
true && false: false
true || false: true
```

## Hint
Read each line's label carefully — the operator is literally written in the label string.
