# Day 3 — Python Loops and Iteration

**Date:** 12 December 2026  
**Learning Area:** Python Programming  
**Status:** Practical exercises completed

## 1. Learning Objectives

Today's lesson focused on understanding how Python repeats instructions using loops.

Topics covered:

- `for` loops
- `while` loops
- The `range()` function
- Loop counters
- Accumulators
- `break` and `continue`
- Boolean flags
- Loop conditions and termination
- Combining loops with conditional statements

## 2. Key Concepts Learned

### For Loops

A `for` loop executes a block of code repeatedly, usually by iterating over a sequence or range of values.

Example:

```python
for number in range(1, 6):
    print(number)
```

This prints numbers 1 through 5.

### While Loops

A `while` loop repeats instructions as long as its condition remains true.

Example:

```python
attempts = 0

while attempts < 5:
    print("Attempt:", attempts + 1)
    attempts += 1
```

### Range()

The `range()` function generates a sequence of numbers.

It can accept three arguments:

- Start
- Stop
- Step

The stop value is excluded.

### Break and Continue

- `break` terminates a loop immediately.
- `continue` skips the remaining instructions in the current iteration and moves to the next iteration.

### Counters and Accumulators

A counter tracks how many times something happens.

An accumulator stores and updates a running total.

Example:

```python
total = 0

for number in range(1, 101):
    total += number

print(total)
```

Output: `5050`

### Boolean Flags

A Boolean flag stores either `True` or `False` to represent a condition or state.

In the Number Guessing Game, I used:

```python
guessed_correctly = False
```

When the player guessed correctly, the value changed to `True`.

## 3. Practical Exercises

| Exercise | Description | Status |
|---|---|---|
| Multiplication Table | Generate a multiplication table using a for loop. | Completed |
| Sum of Numbers | Calculate the sum of numbers from 1 to 100. | Completed |
| Password Attempts | Create a password system with a maximum of three incorrect attempts. | Completed |
| Number Guessing Game | Build an interactive guessing game with five attempts. | Completed |

## 4. Major Programming Challenges

### Challenge 1: Incorrect Accumulator

Initially, I used:

```python
total = total + 1
```

I learned that this only increases the total by one each iteration.

The correct approach was:

```python
total = total + number
```

### Challenge 2: Incorrect Counter Update

I initially wrote:

```python
attempts + 1
```

I learned that this does not update the variable.

The correct approach is:

```python
attempts += 1
```

### Challenge 3: Infinite or Incorrect Loop Behaviour

I learned that loop conditions must be designed carefully to prevent unintended repetitions or incorrect attempt counts.

### Challenge 4: Boolean Flag Placement

I initially placed the Boolean update after `break`.

I learned that `break` immediately terminates the loop, meaning instructions after it will not execute.

The Boolean flag must therefore be updated before `break`.

## 5. Final Project: Number Guessing Game

I developed an interactive number guessing game.

The program:

- Stores a secret number.
- Accepts guesses from the player.
- Tells the player whether a guess is too high or too low.
- Tracks the number of attempts.
- Allows a maximum of five guesses.
- Stops when the player guesses correctly.
- Displays a game-over message when all attempts are exhausted.

The program was tested successfully in three scenarios:

1. Correct guess on the first attempt.
2. Correct guess on the second attempt.
3. Five incorrect guesses followed by a game-over message.

## 6. Key Lessons

Today's most important lessons:

1. Loops help automate repetitive tasks.
2. Counters must be updated correctly.
3. Accumulators must preserve and update running totals.
4. Loop conditions determine when repetition stops.
5. The placement and order of instructions affect program behaviour.
6. Debugging logical errors is as important as correcting syntax errors.

## 7. Personal Reflection

Today I learned how to make programs repeat tasks rather than execute instructions only once.

The Number Guessing Game was particularly useful because it required me to combine loops, conditional statements, counters and Boolean variables.

I also learned that a program can run without syntax errors but still contain logical errors. Testing different scenarios helped me identify and correct those errors.

My next objective is to become more independent when designing solutions rather than relying on guided corrections.

## 8. GitHub Progress

- Multiplication Table: saved and pushed.
- Number Guessing Game: saved and pushed.
- Sum of Numbers: practised; separate file still to be saved.
- Password Attempts: practised; separate file still to be saved.# Day 3 — Python Loops and Iteration


