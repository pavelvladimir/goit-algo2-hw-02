# Task 2

Task 2 solves the rod-cutting problem through two dynamic-programming methods.

- Memoization recursively evaluates each remaining rod length once and caches
  its optimal profit and pieces.
- Tabulation fills an unbounded-knapsack profit table and remembers which final
  piece reconstructs each state.
- Both return `max_profit`, `cuts`, and `number_of_cuts`.

Both approaches run in `O(n²)` time and use `O(n)` dynamic-programming space.
