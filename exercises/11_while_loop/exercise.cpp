// Exercise 11: While Loop
// =======================
// A while loop repeats as long as its condition is true.
// Use it when you don't know in advance how many times to loop.
//
//   while (condition) {
//       // body
//   }
//
// A do-while always runs the body AT LEAST ONCE, then checks:
//
//   do {
//       // body
//   } while (condition);
//
// TASK: Fix the infinite loop bug and complete the do-while.
//
// Expected output:
//   Countdown: 5 4 3 2 1 Liftoff!
//   Doubling: 1 2 4 8 16

#include <iostream>

int main() {
    // BUG: this loop never ends because 'n' never changes — fix it
    int n = 5;
    std::cout << "Countdown: ";
    while (n > 0) {
        std::cout << n << " ";
        // TODO: decrease n by 1 so the loop eventually ends
    }
    std::cout << "Liftoff!" << std::endl;

    // TODO: complete the do-while that doubles 'val' while it's < 20
    int val = 1;
    std::cout << "Doubling: ";
    do {
        std::cout << val << " ";
        // TODO: double val
    } while (???);  // TODO: condition — keep going while val < 20

    std::cout << std::endl;

    return 0;
}
