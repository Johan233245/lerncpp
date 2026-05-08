// Exercise 17: References
// ========================
// A reference is an alias — another name for an existing variable.
//
//   int x = 10;
//   int& ref = x;   // ref is another name for x
//   ref = 20;       // changes x too! both point to same memory
//
// Key uses of references:
// 1. Pass-by-reference: let a function modify the caller's variable
// 2. Avoid copying large objects when passing to functions
//
// Without reference (pass by value — function gets a COPY):
//   void addOne(int n) { n++; }   // caller's variable unchanged
//
// With reference (pass by reference — function gets the REAL thing):
//   void addOne(int& n) { n++; }  // caller's variable IS changed
//
// TASK: Fix the 'double_it' function so it actually doubles the argument.
//
// Expected output:
//   Before: 5
//   After: 10

#include <iostream>

// BUG: this function takes a copy — caller never sees the change
// Fix it by making 'n' a reference parameter
void double_it(int n) {
    n *= 2;
}

int main() {
    int value = 5;
    std::cout << "Before: " << value << std::endl;
    double_it(value);
    std::cout << "After: " << value << std::endl;

    return 0;
}
