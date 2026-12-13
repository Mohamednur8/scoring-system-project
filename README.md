# Tournament Management System

## Overview

A Python-based tournament management system designed to manage participants, teams, events, scores and tournament leaderboards.

The system provides a menu-driven interface that allows users to manage tournament information and calculate rankings based on scores.

## Features

### 🔐 Login System

* Username and password authentication
* Limited login attempts
* Access denied after multiple failed attempts

### 👥 Participant Management

* Add individual participants
* View participants
* Edit participant information
* Delete participants

### 🏆 Team Management

* Create teams
* Add team members
* View teams and team members
* Edit team names and members
* Delete team members

### 🏟️ Event Management

* Create events for teams or individuals
* Support for athletic and academic events
* View events
* Edit events
* Delete events

### 📊 Scoring & Leaderboards

* Enter scores for participants and teams
* Store scores using text files
* Calculate rankings based on points
* Sort results from highest to lowest score
* Display ranked leaderboards

## How to Run

You need **Python 3.11 or newer**. No extra libraries are needed.

1. Clone the repository:

   ```bash
   git clone https://github.com/Mohamednur8/scoring-system-project.git
   cd scoring-system-project
   ```

2. Start the program:

   ```bash
   python main.py
   ```

   (On macOS or Linux you may need `python3 main.py`.)

3. Log in with the demo account:

   * **Username:** `momo`
   * **Password:** `123`

4. Use the numbered menu to manage participants, events and scores:

   * `1` Participants: add, view, edit or delete teams and individuals
   * `2` Events: create, view, edit or delete athletic and academic events
   * `3` Scoring system: enter scores and view the ranked leaderboard
   * `4` Exit

All data is saved in `.txt` files in the project folder, so it is kept between runs.

## Screenshot

Viewing the team leaderboard for an athletic event, with teams ranked from highest to lowest score:

![Leaderboard screenshot](screenshot.png)

## Technologies Used

* **Python**
* File handling
* Functions
* Lists
* Conditional statements
* Loops
* String manipulation
* Sorting
* User input

## Skills Demonstrated

* Python programming
* Problem solving
* Logical thinking
* Data management
* File handling
* Debugging and testing
* Software development
* Designing menu-driven applications

## Project Context

Developed as part of my **BTEC Level 3 IT** coursework.

## Future Improvements

* Replace text-file storage with a database such as SQLite
* Improve password security using password hashing
* Add a graphical user interface
* Add stronger input validation
* Improve the system's error handling
* Add automated testing
* Allow users to export tournament results
