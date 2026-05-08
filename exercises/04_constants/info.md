# Exercise 04 – Constants

## Concept
Adding `const` before a type makes that variable read-only after initialization:

```cpp
const double PI = 3.14159;
const int MAX_SCORE = 100;
```

Trying to reassign a `const` is a **compile error** — the compiler protects you.

## Task
The program has an illegal line that tries to reassign `PI`.
Remove that line so the program compiles and prints:
```
Circle radius: 5
Circumference: 31.4159
```

## Hint
Delete the line `PI = 3.0;` — it's the illegal assignment.
