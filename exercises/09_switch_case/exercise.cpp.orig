// Exercise 09: Switch / Case
// ==========================
// A switch statement is a cleaner way to compare one value against
// many fixed options (works with int, char, enum — NOT strings).
//
//   switch (variable) {
//       case value1:
//           // code
//           break;   ← IMPORTANT: stops falling through to next case
//       case value2:
//           // code
//           break;
//       default:     ← runs if no case matched
//           // code
//   }
//
// TASK: Complete the switch so the output is:
//   Day 3 is: Wednesday

#include <iostream>

int main() {
    int day = 3;
    std::string day_name;

    switch (day) {
        case 1:
            day_name = "Monday";
            break;
        case 2:
            day_name = "Tuesday";
            break;
        // TODO: add case 3 for Wednesday
        case 4:
            day_name = "Thursday";
            break;
        case 5:
            day_name = "Friday";
            break;
        default:
            day_name = "Weekend";
            break;
    }

    std::cout << "Day " << day << " is: " << day_name << std::endl;

    return 0;
}
