# Exercise 18 – Pointers

## Concept
A pointer holds a **memory address**:

```
Variable x:   [ 42 ]  ← stored at address 0x7ffd1234
Pointer ptr:  [ 0x7ffd1234 ]  ← stores x's address
```

```cpp
int x = 42;
int* ptr = &x;   // & = "address of"
*ptr             // 42  ← * = "value at address"
*ptr = 99;       // changes x
```

Two key operators:
- `&` (address-of) — gives you the address of a variable
- `*` (dereference) — follows the address to get/set the value

## Task
Fill in `???` to:
1. Make `ptr` point to `x` (use `&`)
2. Print `x`'s value through `ptr` (use `*`)

Expected output:
```
Value: 42
Address is not null: true
Via pointer: 42
After change: 99
```

## Hint
- `int* ptr = &x;` — the `&` gives you x's address
- `*ptr` — the `*` follows the pointer to the value
