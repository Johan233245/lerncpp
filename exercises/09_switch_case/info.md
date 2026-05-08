# Exercise 09 – Switch / Case

## Concept
`switch` is great when you want to match one variable against many values:

```cpp
switch (day) {
    case 1:
        std::cout << "Monday";
        break;
    case 2:
        std::cout << "Tuesday";
        break;
    default:
        std::cout << "Unknown";
}
```

**Always include `break`** after each case, otherwise execution "falls through" into the next case.

## Task
Add the missing `case 3` for Wednesday so the output is:
```
Day 3 is: Wednesday
```

## Hint
```cpp
case 3:
    day_name = "Wednesday";
    break;
```
Add it between `case 2` and `case 4`.
