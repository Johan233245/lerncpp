// Exercise 23: Encapsulation (Private + Getters/Setters)
// =======================================================
// Encapsulation means hiding the internal data of a class and
// controlling access to it through methods.
//
//   class BankAccount {
//   private:              ← only this class can touch 'balance'
//       double balance;
//
//   public:               ← outsiders use these methods
//       double get_balance() { return balance; }
//       void deposit(double amount) {
//           if (amount > 0) balance += amount;  // validated!
//       }
//   };
//
// Benefits: the class controls HOW its data changes.
// You can add validation (no negative deposits, etc.)
//
// TASK: Complete the Counter class.
//   - 'count' must be private
//   - Add get_count() to read it
//   - Add increment() to add 1
//   - Add reset() to set it back to 0
//
// Expected output:
//   Count: 0
//   Count: 1
//   Count: 2
//   Count: 3
//   After reset: 0

#include <iostream>

class Counter {
private:
    int count;

public:
    Counter() {
        count = 0;
    }

    // TODO: add get_count() → returns count


    // TODO: add increment() → adds 1 to count


    // TODO: add reset() → sets count back to 0

};

int main() {
    Counter c;
    std::cout << "Count: " << c.get_count() << std::endl;
    c.increment();
    std::cout << "Count: " << c.get_count() << std::endl;
    c.increment();
    std::cout << "Count: " << c.get_count() << std::endl;
    c.increment();
    std::cout << "Count: " << c.get_count() << std::endl;
    c.reset();
    std::cout << "After reset: " << c.get_count() << std::endl;

    return 0;
}
