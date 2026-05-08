# Exercise 05 – Data Types

## Concept
Choosing the right type is important. Using the wrong type causes compiler errors or silently loses data.

| Type | Use for | Example |
|------|---------|---------|
| `int` | whole numbers | `42` |
| `double` | decimal numbers | `3.14` |
| `char` | single character | `'A'` |
| `bool` | true/false | `true` |
| `std::string` | text | `"hello"` |

## Task
Fix the three type bugs so the output is:
```
Score: 250
Price: 19.99
Grade: A
Alive: true
```

## Hint
- `score` holds a whole number → use `int`
- `price` has decimals → use `double`
- `grade` is a single letter → use `char` and keep the single quotes around `'A'`
