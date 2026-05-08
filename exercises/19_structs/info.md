# Exercise 19 – Structs

## Concept
A `struct` bundles related data together into a single type:

```cpp
struct Person {
    std::string name;
    int age;
};

Person p;
p.name = "Alice";
p.age  = 30;

// Or initialize all at once:
Person p2 = {"Bob", 25};
```

Access fields with the **dot operator** (`.`).

## Task
Define a `Student` struct with `name`, `age`, and `gpa`, then create one and fill it in.

Expected output:
```
Name: Emma
Age: 21
GPA: 3.8
Honour roll: true
```

## Hint
```cpp
struct Student {
    std::string name;
    int age;
    double gpa;
};
```
Then in main:
```cpp
Student s;
s.name = "Emma";
s.age  = 21;
s.gpa  = 3.8;
```
