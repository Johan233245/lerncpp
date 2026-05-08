// Exercise 18: Pointers
// ======================
// A pointer stores a MEMORY ADDRESS — it "points to" another variable.
//
//   int x = 42;
//   int* ptr = &x;   // ptr holds the address of x
//                    // & means "address of"
//
//   *ptr             // dereference: gets the VALUE at the address → 42
//   *ptr = 100;      // changes x through the pointer
//
//   ptr              // the address itself (like a house number)
//   *ptr             // the value at that address (the house contents)
//
// Pointers are more explicit than references — you can see the
// address operator (&) and dereference operator (*) in the code.
//
// TASK: Fill in the ??? to make the program compile and print:
//   Value: 42
//   Address is not null: true
//   Via pointer: 42
//   After change: 99

#include <iostream>

int main() {
    int x = 42;
    int* ptr = ???;   // TODO: make ptr point to x

    std::cout << "Value: " << x << std::endl;
    std::cout << std::boolalpha;
    std::cout << "Address is not null: " << (ptr != nullptr) << std::endl;
    std::cout << "Via pointer: " << ??? << std::endl;  // TODO: dereference ptr

    *ptr = 99;   // change x through the pointer
    std::cout << "After change: " << x << std::endl;

    return 0;
}
