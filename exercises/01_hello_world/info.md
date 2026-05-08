# Exercise 01 – Hello, World!

## Concept
Every C++ program must have a `main()` function — this is where execution begins.
To print to the screen, use:

```cpp
std::cout << "your text here" << std::endl;
```

- `std::cout` is the standard output stream (think of it as "console out")
- `<<` feeds data into the stream
- `std::endl` moves to the next line

The `#include <iostream>` at the top pulls in the library that gives you `std::cout`.

## Task
Make the program print exactly:
```
Hello, World!
```

## Hint
Add this line inside `main()`, replacing the TODO comment:
```cpp
std::cout << "Hello, World!" << std::endl;
```
