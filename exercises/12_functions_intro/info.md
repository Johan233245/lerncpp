# Exercise 12 – Functions: Introduction

## Concept
Functions let you name and reuse a block of code:

```cpp
void sayHello() {
    std::cout << "Hello!" << std::endl;
}

int main() {
    sayHello();  // call it
    sayHello();  // call it again
}
```

A function with a **parameter** accepts input:
```cpp
void greet(std::string name) {
    std::cout << "Hello, " << name << "!" << std::endl;
}
```

`void` means the function returns nothing.

## Task
Define `greet(std::string name)` that prints `Hello, <name>!`

Expected output:
```
Hello, Alice!
Hello, Bob!
Hello, Carol!
```

## Hint
```cpp
void greet(std::string name) {
    std::cout << "Hello, " << name << "!" << std::endl;
}
```
Place this definition *above* `main`.
