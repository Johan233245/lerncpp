# Exercise 24 – Type Conversion

## Concept
Converting between types:

```cpp
// Implicit (automatic, may lose precision)
int i = 3.7;   // i = 3 — no warning by default!

// Explicit (static_cast — visible and intentional)
int j = static_cast<int>(3.7);        // j = 3
double d = static_cast<double>(7) / 2; // d = 3.5
```

Forcing real division: cast at least one operand to `double`:
```cpp
int a = 7, b = 2;
double result = static_cast<double>(a) / b;  // 3.5
```

## Task
Fix the real division and two `static_cast` conversions.

Expected output:
```
Integer division: 3
Real division: 3.5
double to int: 9
int to double: 4.0
```

## Hint
- Real division: `static_cast<double>(a) / b`
- double to int: `static_cast<int>(x)`
- int to double: `static_cast<double>(y)` (then `<< ".0"` is already in the code)
