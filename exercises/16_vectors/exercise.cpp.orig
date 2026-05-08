// Exercise 16: Vectors
// ====================
// std::vector is a dynamic array — it can grow and shrink at runtime.
// This is what you'll use most of the time instead of plain arrays.
//
//   #include <vector>
//   std::vector<int> v = {1, 2, 3};
//   v.push_back(4);     → adds 4 to the end:  {1, 2, 3, 4}
//   v.size()            → number of elements
//   v[0]                → first element (same as arrays)
//   v.pop_back()        → removes the last element
//
// You can loop over a vector with a "range-for" loop:
//   for (int x : v) { ... }   ← reads as "for each x in v"
//
// TASK: Complete the code so the output is:
//   After adding: 10 20 30 40 50
//   Size: 5
//   After removing last: 10 20 30 40

#include <iostream>
#include <vector>

int main() {
    std::vector<int> nums = {10, 20, 30};

    // TODO: add 40 and 50 to the vector using push_back


    std::cout << "After adding: ";
    for (int n : nums) {
        std::cout << n << " ";
    }
    std::cout << std::endl;

    std::cout << "Size: " << nums.size() << std::endl;

    // TODO: remove the last element


    std::cout << "After removing last: ";
    for (int n : nums) {
        std::cout << n << " ";
    }
    std::cout << std::endl;

    return 0;
}
