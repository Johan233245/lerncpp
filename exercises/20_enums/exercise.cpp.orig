// Exercise 20: Enums
// ===================
// An enum (enumeration) defines a named set of integer constants.
// Use it when a variable should only hold one of a fixed set of values.
//
//   enum class Color { Red, Green, Blue };
//   Color c = Color::Red;
//
// 'enum class' (scoped enum) is preferred in modern C++ because it
// won't clash with other names and requires the Color:: prefix.
//
// You can use enums in switch statements for clean, readable code:
//
//   switch (c) {
//       case Color::Red:   std::cout << "Red";   break;
//       case Color::Green: std::cout << "Green"; break;
//       ...
//   }
//
// TASK: Complete the switch so the output is:
//   Direction: North
//   Opposite: South

#include <iostream>

enum class Direction { North, South, East, West };

std::string direction_name(Direction d) {
    switch (d) {
        case Direction::North: return "North";
        // TODO: add cases for South, East, West
        default:               return "Unknown";
    }
}

Direction opposite(Direction d) {
    switch (d) {
        case Direction::North: return Direction::South;
        // TODO: add cases for South→North, East→West, West→East
        default:               return d;
    }
}

int main() {
    Direction dir = Direction::North;
    std::cout << "Direction: " << direction_name(dir)           << std::endl;
    std::cout << "Opposite: "  << direction_name(opposite(dir)) << std::endl;

    return 0;
}
