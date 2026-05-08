// Exercise 08: If / Else
// ======================
// if / else lets your program make decisions:
//
//   if (condition) {
//       // runs when condition is true
//   } else if (other_condition) {
//       // runs when other_condition is true
//   } else {
//       // runs when all conditions are false
//   }
//
// TASK: Complete the grade classifier below.
//   Rules:
//     score >= 90  → "A"
//     score >= 80  → "B"
//     score >= 70  → "C"
//     score >= 60  → "D"
//     anything else → "F"
//
//   With score = 85 the output must be:
//     Score: 85
//     Grade: B

#include <iostream>

int main() {
    int score = 85;
    std::string grade;

    // TODO: complete the if/else chain to assign the correct grade

    std::cout << "Score: " << score << std::endl;
    std::cout << "Grade: " << grade << std::endl;

    return 0;
}
