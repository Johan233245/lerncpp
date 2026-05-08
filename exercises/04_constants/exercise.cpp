// Exercise 04: Constants
// ======================
// A constant is a variable whose value cannot change after it's set.
// Use the keyword 'const' before the type.
//
//   const double PI = 3.14159;
//   PI = 3.0;   // ← ERROR! Cannot change a const
//
// Constants make your code safer (no accidental changes) and
// more readable (PI is clearer than 3.14159 scattered everywhere).
//
// TASK: The code below tries to change a constant, which is illegal.
//       Fix it so the program compiles and prints:
//         Circle radius: 5
//         Circumference: 31.4159

#include <iostream>

int main() {
    const double PI = 3.14159;
    const int radius = 5;

    // BUG: someone tried to reassign a const — remove or fix this line
    PI = 3.0;

    double circumference = 2 * PI * radius;

    std::cout << "Circle radius: " << radius << std::endl;
    std::cout << "Circumference: " << circumference << std::endl;

    return 0;
}
