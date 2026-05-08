// Exercise 07: Comparison & Logical Operators
// =============================================
// Comparison operators compare two values and return bool (true/false):
//
//   ==   equal to              5 == 5  → true
//   !=   not equal to          5 != 3  → true
//   <    less than             3 < 5   → true
//   >    greater than          5 > 3   → true
//   <=   less than or equal    5 <= 5  → true
//   >=   greater than or equal 6 >= 5  → true
//
// Logical operators combine booleans:
//   &&   AND  (both must be true)   true && false → false
//   ||   OR   (at least one true)   true || false → true
//   !    NOT  (flips the value)     !true         → false
//
// TASK: Replace each ??? with the correct operator so the output is:
//   5 == 5: true
//   5 != 3: true
//   3 < 5: true
//   5 > 8: false
//   true && false: false
//   true || false: true

#include <iostream>

int main() {
    std::cout << std::boolalpha;
    std::cout << "5 == 5: "        << (5 ??? 5)          << std::endl;
    std::cout << "5 != 3: "        << (5 ??? 3)          << std::endl;
    std::cout << "3 < 5: "         << (3 ??? 5)          << std::endl;
    std::cout << "5 > 8: "         << (5 ??? 8)          << std::endl;
    std::cout << "true && false: " << (true ??? false)   << std::endl;
    std::cout << "true || false: " << (true ??? false)   << std::endl;

    return 0;
}
