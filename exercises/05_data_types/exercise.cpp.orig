// Exercise 05: Data Types
// =======================
// C++ has several built-in numeric types. Choosing the right one matters
// because they differ in size, range, and precision.
//
//   Type        | Typical size | Example values
//   ------------|--------------|-------------------------
//   int         | 4 bytes      | -2 billion to +2 billion
//   long long   | 8 bytes      | much larger range
//   float       | 4 bytes      | ~7 decimal digits
//   double      | 8 bytes      | ~15 decimal digits
//   char        | 1 byte       | 'A' (stored as number 65)
//   bool        | 1 byte       | true (1) or false (0)
//
// TASK: Fix the type mismatches so the program compiles and prints:
//   Score: 250
//   Price: 19.99
//   Grade: A
//   Alive: true

#include <iostream>

int main() {
    // BUG 1: 250 is a whole number, not text — wrong type
    std::string score = 250;

    // BUG 2: 19.99 needs decimals — int truncates them
    int price = 19.99;

    // BUG 3: 'A' is a single character, not a double
    double grade = 'A';

    bool alive = true;

    std::cout << "Score: " << score << std::endl;
    std::cout << "Price: " << price << std::endl;
    std::cout << "Grade: " << grade << std::endl;
    std::cout << "Alive: " << std::boolalpha << alive << std::endl;

    return 0;
}
