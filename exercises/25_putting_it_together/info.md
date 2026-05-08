# Exercise 25 – Putting It All Together

## Concept
This exercise combines everything from the course:
- Structs to hold data
- Classes with private data and public methods
- Vectors to store a collection of objects
- Loops to iterate
- Functions for logic
- `if/else` for decisions
- `std::setw` / `std::left` for formatting output

## Task
Implement:
1. `letter_grade(int score)` — returns A/B/C/D/F
2. `Gradebook::average()` — sums all scores, divides by count
3. `Gradebook::print_report()` — prints the formatted report

Expected output:
```
=== Grade Report ===
Alice  : 92 (A)
Bob    : 74 (C)
Carol  : 88 (B)
Dave   : 55 (F)
Class average: 77.25
```

## Hint
```cpp
std::string letter_grade(int score) {
    if (score >= 90) return "A";
    else if (score >= 80) return "B";
    else if (score >= 70) return "C";
    else if (score >= 60) return "D";
    else return "F";
}

double average() {
    int total = 0;
    for (Student& s : students) total += s.score;
    return static_cast<double>(total) / students.size();
}

void print_report() {
    std::cout << "=== Grade Report ===" << std::endl;
    for (Student& s : students) {
        std::cout << std::left << std::setw(6) << s.name
                  << " : " << s.score
                  << " (" << letter_grade(s.score) << ")" << std::endl;
    }
    std::cout << "Class average: " << average() << std::endl;
}
```
