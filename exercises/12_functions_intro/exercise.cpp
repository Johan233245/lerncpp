// Exercise 12: Functions – Introduction
// =======================================
// A function is a named, reusable block of code.
// Define it once, call it many times.
//
//   return_type function_name(parameters) {
//       // body
//       return value;   ← use 'void' return type if nothing to return
//   }
//
// Functions must be defined BEFORE they are called
// (or declared with a prototype above main).
//
// TASK: Write a function called 'greet' that takes a std::string name
//       and prints "Hello, <name>!" to the screen.
//       Then call it three times from main.
//
// Expected output:
//   Hello, Alice!
//   Hello, Bob!
//   Hello, Carol!

#include <iostream>
#include <string>

// TODO: define the 'greet' function here (return type: void)


int main() {
    // TODO: call greet three times
    greet("Alice");
    greet("Bob");
    greet("Carol");

    return 0;
}
