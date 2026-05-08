// Exercise 22: Constructors
// ==========================
// A constructor is a special method that runs automatically when
// an object is created. It initializes the object's fields.
//
//   class Dog {
//   public:
//       std::string name;
//       int age;
//
//       // Constructor — same name as the class, no return type
//       Dog(std::string n, int a) {
//           name = n;
//           age  = a;
//       }
//   };
//
//   Dog d("Rex", 3);   // constructor called automatically
//   std::cout << d.name;  // Rex
//
// Without a constructor you'd have to set every field manually.
// With one, you can create a fully-initialised object in one line.
//
// TASK: Add a constructor to the 'Car' class so the output is:
//   Make: Toyota
//   Year: 2022
//   Started: false

#include <iostream>
#include <string>

class Car {
public:
    std::string make;
    int year;
    bool started;

    // TODO: add a constructor that takes 'make' and 'year' as parameters
    //       and sets started = false automatically


    void start() {
        started = true;
    }
};

int main() {
    Car c("Toyota", 2022);   // should work once constructor is added

    std::cout << "Make: "    << c.make    << std::endl;
    std::cout << "Year: "    << c.year    << std::endl;
    std::cout << std::boolalpha;
    std::cout << "Started: " << c.started << std::endl;

    return 0;
}
