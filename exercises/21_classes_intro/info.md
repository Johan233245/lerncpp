# Exercise 21 – Classes: Introduction

## Concept
A `class` bundles data (**fields**) and behaviour (**methods**) together:

```cpp
class Circle {
public:
    double radius;

    double area() {
        return 3.14159 * radius * radius;
    }
};

Circle c;
c.radius = 5.0;
std::cout << c.area();  // 78.5...
```

Methods inside a class can directly access the class's own fields (`width`, `height`).

## Task
Add two methods to `Rectangle`:
- `area()` → returns `width * height`
- `perimeter()` → returns `2 * (width + height)`

Expected output:
```
Width: 5
Height: 3
Area: 15
Perimeter: 16
```

## Hint
```cpp
double area() {
    return width * height;
}

double perimeter() {
    return 2 * (width + height);
}
```
Place these inside the `class Rectangle { ... };` block.
