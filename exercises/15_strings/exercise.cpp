// Exercise 15: Strings
// ====================
// std::string is C++'s built-in text type.
// It's much more convenient than C-style char arrays.
//
// Useful operations:
//   s.length()       → number of characters
//   s + " world"     → concatenation (joining strings)
//   s[0]             → first character (like an array)
//   s.substr(pos, n) → n characters starting at pos
//   s.find("lo")     → position of "lo" (or std::string::npos if not found)
//
// TASK: Complete the missing expressions so the output is:
//   Message: Hello, World!
//   Length: 13
//   First char: H
//   Substring: Hello
//   Contains 'World': true

#include <iostream>
#include <string>

int main() {
    std::string msg = "Hello, World!";

    std::cout << "Message: "         << msg              << std::endl;
    std::cout << "Length: "          << ???              << std::endl;  // number of chars
    std::cout << "First char: "      << ???              << std::endl;  // first character
    std::cout << "Substring: "       << ???              << std::endl;  // first 5 chars
    std::cout << std::boolalpha;
    std::cout << "Contains 'World': "<< (msg.find("World") != std::string::npos) << std::endl;

    return 0;
}
