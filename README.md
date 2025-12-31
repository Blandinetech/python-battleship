# Python Battleship

## Overview

This project is a console-based implementation of the classic Battleship game, developed in Python as a way to strengthen my understanding of object-oriented programming and modular design.

Rather than focusing on complex visuals, the goal was to build a clear and functional game logic using classes, objects, and clean interactions between components.

## Project Purpose

I built this project to practice designing small systems in Python, especially:
- modeling real-world concepts with classes
- separating responsibilities across modules
- writing logic that is easy to extend and reason about

This project reflects my approach to learning: understanding *why* things work, not just making them work.

## Features

- Object-oriented design using custom `Point` and `Ship` classes
- Hit detection and ship status tracking
- Clear game loop with user input validation
- Modular execution using `python -m battleship`
- Code structured for future extensibility

## How to Run

From the project root directory:

```bash
python -m battleship

```

Enter coordinates in the format `x,y` to play, or type `quit` to exit the game.

## Concepts Demonstrated

- Object-oriented programming in Python
- Dunder methods (`__str__`, `__repr__`, `__eq__`)
- Lists, loops, and conditional logic
- Basic game-state management
- Thinking ahead about extensibility (e.g. adapting the logic to 3D coordinates)

## Reflections and Possible Improvements

While the current version focuses on clarity and core logic, possible future improvements include:

- ending the game automatically when all ships are sunk
- adding a grid-based visual representation
- extending the game logic to support 3D coordinates

My main focus here was keeping the project focused and readable.

## Technologies

- Python 3