# Exercise 16 – Vectors

## Concept
`std::vector` is a resizable array — the workhorse of C++ collections:

```cpp
#include <vector>
std::vector<int> v = {1, 2, 3};
v.push_back(4);   // {1, 2, 3, 4}
v.pop_back();     // {1, 2, 3}
v.size();         // 3
v[0];             // 1
```

Range-for loop over a vector:
```cpp
for (int x : v) {
    std::cout << x << " ";
}
```

## Task
Add 40 and 50 using `push_back`, then remove the last element with `pop_back`.

Expected output:
```
After adding: 10 20 30 40 50
Size: 5
After removing last: 10 20 30 40
```

## Hint
- `nums.push_back(40);` then `nums.push_back(50);`
- `nums.pop_back();`
