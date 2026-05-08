# Exercise 10 – For Loop

## Concept
The `for` loop has three parts: **initialize**, **condition**, **update**:

```cpp
for (int i = 1; i <= 5; i++) {
    std::cout << i << std::endl;
}
// Prints: 1 2 3 4 5
```

To accumulate a sum:
```cpp
int sum = 0;
for (int i = 1; i <= 10; i++) {
    sum += i;   // same as: sum = sum + i
}
```

## Task
Write two loops so the output is:
```
1
2
3
4
5
Sum 1-10: 55
```

## Hint
- First loop: `for (int i = 1; i <= 5; i++)` then print `i`
- Second loop: `for (int i = 1; i <= 10; i++)` then `sum += i;`
