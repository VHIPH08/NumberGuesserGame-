# NumberGuesserGame-
Number Guesser

A simple console-based number guessing game written in Python.

Description

The game generates a random number within a user-defined range. The player must guess the number within a limited number of attempts.

After each incorrect guess, the game provides hints and dynamically updates the possible range of values. The application also tracks statistics between sessions and stores them in a JSON file.

Features
Custom number range
Custom number of attempts
Input validation
Hints after incorrect guesses
Dynamic range narrowing
Detection of impossible guesses
Game statistics
Statistics persistence using JSON
Multiple game sessions without restarting the program
Enum-based game result handling
Dataclass-based statistics storage
Requirements
Python 3.10 or newer
Installation

Clone the repository:

git clone <repository-url>
cd NumberGuesser
Running the Game
python main.py
How to Play
Start the game.
Choose the number of attempts.
Enter the minimum and maximum values of the range.
Try to guess the generated number.
Follow the hints:
"Your number is larger!"
"Your number is smaller!"
Continue playing or exit when finished.
Statistics

The game stores statistics in:

statistics.json

Tracked data:

Total games played
Total wins
Total losses
Win rate

Statistics can be:

Viewed
Saved
Deleted
Technologies Used
Python
Dataclasses
Enum
JSON
Future Improvements
Type hints for all methods
Unit tests
Difficulty levels
High score system
Loading statistics on startup
Better project structure
Separation of game logic and user interface
Project Status

This project was created as a learning exercise to practice:

Object-Oriented Programming (OOP)
Input validation
File handling
JSON serialization
Enums
Dataclasses
Program design and refactoring
