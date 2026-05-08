// Exercise 06: Arithmetic Operators
// ==================================
// C++ supports the standard math operators:
//
//   +   addition          5 + 3  = 8
//   -   subtraction       5 - 3  = 2
//   *   multiplication    5 * 3  = 15
//   /   division          10 / 4 = 2   ← integer division (truncates!)
//   %   modulo (remainder) 10 % 3 = 1
//
// IMPORTANT: When both operands are int, '/' does INTEGER division.
//   10 / 3  →  3  (not 3.33...)
//   Use a double:   10.0 / 3   →  3.333...
//
// TASK: Fill in the ??? so each calculation is correct.
//   The output must be:
//     10 + 3 = 13
//     10 - 3 = 7
//     10 * 3 = 30
//     10 / 3 = 3
//     10 % 3 = 1

#include <iostream>

int main() {
    int a = 10;
    int b = 3;

    std::cout << a << " + " << b << " = " << (???) << std::endl;
    std::cout << a << " - " << b << " = " << (???) << std::endl;
    std::cout << a << " * " << b << " = " << (???) << std::endl;
    std::cout << a << " / " << b << " = " << (???) << std::endl;
    std::cout << a << " % " << b << " = " << (???) << std::endl;

    return 0;
}
