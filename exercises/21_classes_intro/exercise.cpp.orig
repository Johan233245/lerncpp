// Exercise 21: Classes – Introduction
// =====================================
// A class is like a struct but with explicit access control and methods.
//
//   class BankAccount {
//   public:          ← accessible from outside the class
//       std::string owner;
//       double balance;
//
//       void deposit(double amount) {
//           balance += amount;
//       }
//   };
//
// 'public:' means these members are accessible from outside.
// 'private:' (default) means only the class itself can access them.
//
// A class bundles DATA (fields) and BEHAVIOUR (methods) together.
// This is the core idea of Object-Oriented Programming (OOP).
//
// TASK: Complete the Rectangle class so the output is:
//   Width: 5
//   Height: 3
//   Area: 15
//   Perimeter: 16

#include <iostream>

class Rectangle {
public:
    double width;
    double height;

    // TODO: add a method called 'area' that returns width * height


    // TODO: add a method called 'perimeter' that returns 2*(width+height)

};

int main() {
    Rectangle r;
    r.width  = 5;
    r.height = 3;

    std::cout << "Width: "     << r.width       << std::endl;
    std::cout << "Height: "    << r.height      << std::endl;
    std::cout << "Area: "      << r.area()      << std::endl;
    std::cout << "Perimeter: " << r.perimeter() << std::endl;

    return 0;
}
