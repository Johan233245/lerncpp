# Exercise 23 – Encapsulation

## Concept
**Encapsulation** = keep data `private`, expose behaviour `public`.

```cpp
class Temperature {
private:
    double celsius;   // outsiders can't touch this directly

public:
    Temperature(double c) { celsius = c; }
    double get() { return celsius; }
    void set(double c) {
        if (c > -273.15) celsius = c;  // physics check!
    }
};
```

This protects the data — nobody can accidentally set temperature below absolute zero.

## Task
Add three public methods to `Counter`:
- `get_count()` → returns `count`
- `increment()` → adds 1 to `count`
- `reset()` → sets `count` to 0

Expected output:
```
Count: 0
Count: 1
Count: 2
Count: 3
After reset: 0
```

## Hint
```cpp
int get_count() { return count; }
void increment() { count++; }
void reset() { count = 0; }
```
