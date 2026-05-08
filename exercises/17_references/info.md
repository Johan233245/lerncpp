# Exercise 17 – References

## Concept
A reference is an alias — it's another name for the **same** variable:

```cpp
int x = 10;
int& ref = x;
ref = 99;
std::cout << x;  // 99 — x was changed through ref
```

**Pass-by-reference** lets a function modify the caller's variable:

```cpp
void increment(int& n) {
    n++;  // modifies the original
}

int a = 5;
increment(a);
// a is now 6
```

Without the `&`, the function receives a **copy** and the original is unchanged.

## Task
Fix `double_it` so it modifies the caller's variable by adding `&` to the parameter.

Expected output:
```
Before: 5
After: 10
```

## Hint
Change `void double_it(int n)` to `void double_it(int& n)`.
The `&` after the type makes it a reference parameter.
