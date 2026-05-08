# Exercise 13 – Functions: Return Values

## Concept
A function can compute a value and return it:

```cpp
int multiply(int a, int b) {
    return a * b;
}

int result = multiply(3, 4);  // result = 12
```

The type before the function name (`int`, `double`, `bool`) is what you promise to return.

## Task
Implement three functions:
- `square(int n)` → returns `n * n`
- `max_of_two(int a, int b)` → returns the larger value
- `is_even(int n)` → returns `true` if `n % 2 == 0`

Expected output:
```
square(7) = 49
max(4, 9) = 9
is_even(6) = true
is_even(7) = false
```

## Hint
```cpp
int square(int n) {
    return n * n;
}

int max_of_two(int a, int b) {
    if (a > b) return a;
    return b;
}

bool is_even(int n) {
    return n % 2 == 0;
}
```
