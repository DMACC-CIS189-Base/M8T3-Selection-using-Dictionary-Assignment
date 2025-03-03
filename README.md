# M8 T3: Selection using Dictionary Assignment

## Instructions for students

- Implement your solutions in `assignment.py`
- The tests in `test_assignment.py` can be inspected but do not modify them

### Directions - Copy/Pasted from Canvas

In this assignment you will implement a switch/case with a dictionary. You will assign points for attaining a level in a video game. Levels are named N (for novice), B (for beginner), E (for experienced) and A (for advanced). For novice, 50 points is assigned to get the player started. For attaining beginner, 150 points are received. Experienced players receive 300 points while Advanced players 500.

* Write a function called `switch_level` that takes 1 parameter of a level (`N`, `E`, `A`, or `B`) and returns points based on the input
  * Return -1 if the level isn't found
* write a main function that calls switch_level for each level and prints the results