# Exercise 20 – Enums

## Concept
An `enum class` defines a set of named values:

```cpp
enum class Season { Spring, Summer, Autumn, Winter };
Season s = Season::Summer;
```

Enums + switch = very readable code:
```cpp
switch (s) {
    case Season::Spring: std::cout << "Warm";  break;
    case Season::Summer: std::cout << "Hot";   break;
    case Season::Autumn: std::cout << "Cool";  break;
    case Season::Winter: std::cout << "Cold";  break;
}
```

## Task
Complete the two switch statements so the output is:
```
Direction: North
Opposite: South
```

## Hint
For `direction_name`, add:
```cpp
case Direction::South: return "South";
case Direction::East:  return "East";
case Direction::West:  return "West";
```

For `opposite`, add:
```cpp
case Direction::South: return Direction::North;
case Direction::East:  return Direction::West;
case Direction::West:  return Direction::East;
```
