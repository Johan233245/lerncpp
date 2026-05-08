# Exercise 15 – Strings

## Concept
`std::string` is a flexible text type with many built-in methods:

```cpp
std::string s = "Hello";
s.length()       // 5
s[0]             // 'H'
s + ", World"    // "Hello, World"
s.substr(1, 3)   // "ell" (start at index 1, take 3 chars)
s.find("ll")     // 2 (index where "ll" starts)
```

## Task
Replace each `???` with the correct expression:
```
Message: Hello, World!
Length: 13
First char: H
Substring: Hello
Contains 'World': true
```

## Hint
- Length: `msg.length()`
- First char: `msg[0]`
- First 5 chars: `msg.substr(0, 5)`
