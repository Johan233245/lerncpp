// Exercise 14: Arrays
// ====================
// An array holds multiple values of the same type in a row.
//
//   int scores[5] = {90, 85, 78, 92, 88};
//   //               [0] [1] [2] [3] [4]  ← indices start at 0!
//
//   scores[0]  → 90   (first element)
//   scores[4]  → 88   (last element)
//
// Size must be known at compile time and cannot change.
// Accessing index out of bounds is UNDEFINED BEHAVIOR (a common bug).
//
// TASK: Fix the two bugs so the output is:
//   First: 10
//   Last: 50
//   Total: 150

#include <iostream>

int main() {
    int numbers[5] = {10, 20, 30, 40, 50};

    // BUG 1: arrays are 0-indexed — fix the index for "first"
    std::cout << "First: " << numbers[1] << std::endl;

    // BUG 2: last element is at index 4, not 5
    std::cout << "Last: "  << numbers[5] << std::endl;

    // Calculate total using a for loop
    int total = 0;
    for (int i = 0; i < 5; i++) {
        total += numbers[i];
    }
    std::cout << "Total: " << total << std::endl;

    return 0;
}
