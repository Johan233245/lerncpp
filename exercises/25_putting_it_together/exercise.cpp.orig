// Exercise 25: Putting It All Together
// ======================================
// This final exercise combines everything you've learned:
//   - Classes with constructor and encapsulation
//   - Vectors to store objects
//   - Loops to process them
//   - Functions for logic
//   - Conditionals for decisions
//
// TASK: Implement the missing methods in the 'Gradebook' class
//       so the output matches exactly.
//
// Expected output:
//   === Grade Report ===
//   Alice  : 92 (A)
//   Bob    : 74 (C)
//   Carol  : 88 (B)
//   Dave   : 55 (F)
//   Class average: 77.25

#include <iostream>
#include <vector>
#include <string>
#include <iomanip>

struct Student {
    std::string name;
    int score;
};

std::string letter_grade(int score) {
    // TODO: return "A", "B", "C", "D", or "F" based on score
    //   90+ = A, 80+ = B, 70+ = C, 60+ = D, else = F
}

class Gradebook {
private:
    std::vector<Student> students;

public:
    void add(std::string name, int score) {
        students.push_back({name, score});
    }

    // TODO: implement print_report()
    //   - Print "=== Grade Report ===" header
    //   - For each student print: "Name   : score (grade)"
    //     (name padded to 6 chars with std::left and std::setw(6))
    //   - Print "Class average: X" at the end
    void print_report() {

    }

    // TODO: implement average() → returns the mean score as double
    double average() {

    }
};

int main() {
    Gradebook gb;
    gb.add("Alice", 92);
    gb.add("Bob",   74);
    gb.add("Carol", 88);
    gb.add("Dave",  55);

    gb.print_report();

    return 0;
}
