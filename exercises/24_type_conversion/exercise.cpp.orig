// Exercise 24: Type Conversion
// ==============================
// C++ can convert between types automatically (implicit) or
// when you ask it to (explicit / cast).
//
// IMPLICIT (automatic, may lose data silently):
//   double d = 3.99;
//   int i = d;       // i = 3  ← decimal part silently dropped!
//
// EXPLICIT (you're in control):
//   int i = static_cast<int>(3.99);   // i = 3, but you wrote the cast
//
// static_cast<new_type>(value) is the modern C++ way to cast.
// It makes conversions visible and intentional.
//
// TASK: Fix the division so it gives a decimal result, not integer.
//       Also complete the static_cast examples.
//
// Expected output:
//   Integer division: 3
//   Real division: 3.5
//   double to int: 9
//   int to double: 4.0

#include <iostream>

int main() {
    int a = 7, b = 2;

    // Integer division — both operands are int so result is int
    std::cout << "Integer division: " << (a / b) << std::endl;

    // TODO: fix this so it prints 3.5 — cast 'a' to double first
    std::cout << "Real division: " << (a / b) << std::endl;

    double x = 9.99;
    // TODO: use static_cast to convert x to int (truncates decimal)
    std::cout << "double to int: " << ??? << std::endl;

    int y = 4;
    // TODO: use static_cast to convert y to double
    std::cout << "int to double: " << ??? << ".0" << std::endl;

    return 0;
}
