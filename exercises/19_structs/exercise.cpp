// Exercise 19: Structs
// =====================
// A struct groups related variables under one name.
// Think of it as a blueprint for a custom data type.
//
//   struct Point {
//       double x;
//       double y;
//   };
//
//   Point p;         // create a Point variable
//   p.x = 3.0;       // access fields with the dot operator
//   p.y = 4.0;
//
//   Point p2 = {1.0, 2.0};  // initialize all fields at once
//
// TASK: Define a 'Student' struct and use it.
//
// Expected output:
//   Name: Emma
//   Age: 21
//   GPA: 3.8
//   Honour roll: true

#include <iostream>
#include <string>

// TODO: define a struct called 'Student' with fields:
//   - name  (std::string)
//   - age   (int)
//   - gpa   (double)


int main() {
    // TODO: create a Student variable and set:
    //   name = "Emma", age = 21, gpa = 3.8
    Student s;


    std::cout << "Name: "         << s.name         << std::endl;
    std::cout << "Age: "          << s.age           << std::endl;
    std::cout << "GPA: "          << s.gpa           << std::endl;
    std::cout << std::boolalpha;
    std::cout << "Honour roll: "  << (s.gpa >= 3.5)  << std::endl;

    return 0;
}
