# Exercise 22 – Constructors

## Concept
A **constructor** initializes an object when it's created:

```cpp
class Person {
public:
    std::string name;
    int age;

    Person(std::string n, int a) {
        name = n;
        age  = a;
    }
};

Person p("Alice", 30);  // constructor called here
```

Rules:
- Same name as the class
- No return type (not even `void`)
- Called automatically when you create an object

## Task
Add a constructor `Car(std::string m, int y)` that sets `make`, `year`, and `started = false`.

Expected output:
```
Make: Toyota
Year: 2022
Started: false
```

## Hint
```cpp
Car(std::string m, int y) {
    make    = m;
    year    = y;
    started = false;
}
```
