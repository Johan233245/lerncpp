// Exercise 13: Functions – Return Values
// =======================================
// Functions can compute a value and send it back with 'return'.
//
//   int add(int a, int b) {
//       return a + b;   ← sends the result back to the caller
//   }
//
//   int result = add(3, 4);  // result = 7
//
// The return type (int, double, std::string, etc.) must match
// what you actually return.
//
// TASK: Implement three functions:
//   - square(int n)         → returns n * n
//   - max_of_two(int a, int b) → returns the larger of a and b
//   - is_even(int n)        → returns true if n is even, false if odd
//
// Expected output:
//   square(7) = 49
//   max(4, 9) = 9
//   is_even(6) = true
//   is_even(7) = false

#include <iostream>

// TODO: implement square(int n) → int


// TODO: implement max_of_two(int a, int b) → int


// TODO: implement is_even(int n) → bool


int main() {
    std::cout << "square(7) = "   << square(7)          << std::endl;
    std::cout << "max(4, 9) = "   << max_of_two(4, 9)   << std::endl;
    std::cout << std::boolalpha;
    std::cout << "is_even(6) = "  << is_even(6)          << std::endl;
    std::cout << "is_even(7) = "  << is_even(7)          << std::endl;

    return 0;
}
