# Exercise 08 – If / Else

## Concept
`if/else` lets your program choose different paths:

```cpp
int age = 20;

if (age >= 18) {
    std::cout << "Adult" << std::endl;
} else {
    std::cout << "Minor" << std::endl;
}
```

Chain multiple conditions with `else if`:

```cpp
if (score >= 90) {
    grade = "A";
} else if (score >= 80) {
    grade = "B";
} else {
    grade = "F";
}
```

## Task
Complete the if/else chain so that with `score = 85` the output is:
```
Score: 85
Grade: B
```

Grading rules:
- 90+ → A
- 80+ → B
- 70+ → C
- 60+ → D
- else → F

## Hint
```cpp
if (score >= 90) {
    grade = "A";
} else if (score >= 80) {
    grade = "B";
} // ... continue the pattern
```
