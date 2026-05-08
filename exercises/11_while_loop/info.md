# Exercise 11 – While Loop

## Concept
`while` loops check the condition *before* each iteration:

```cpp
int i = 0;
while (i < 5) {
    std::cout << i << " ";
    i++;
}
// Prints: 0 1 2 3 4
```

`do-while` checks the condition *after* — body runs at least once:

```cpp
int i = 0;
do {
    std::cout << i << " ";
    i++;
} while (i < 5);
```

**Common bug:** forgetting to update the variable → infinite loop.

## Task
1. Fix the countdown `while` loop (add `n--` inside the loop)
2. Complete the `do-while`: double `val` each iteration, stop when `val >= 20`

Expected output:
```
Countdown: 5 4 3 2 1 Liftoff!
Doubling: 1 2 4 8 16
```

## Hint
- Inside the while: add `n--;` (shorthand for `n = n - 1`)
- Inside the do-while: add `val *= 2;` (shorthand for `val = val * 2`)
- The while condition: `val < 20`
