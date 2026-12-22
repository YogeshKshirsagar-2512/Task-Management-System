# Python CLI Task Management System

A lightweight command-line task manager built to practice core Python fundamentals: lists, sets, functions, loops, conditionals, and interactive terminal I/O.

## Features
- Add tasks, view pending/completed status, mark tasks completed, and delete tasks via a 5-option menu.

## Usage
```bash
git clone https://github.com/YogeshKshirsagar-2512/Task-Management-System.git
cd Task-Management-System
python "Python Projects/Task_Manager/Task_code.py"
```

## Known Limitations & Next Improvements
- In-memory only (tasks reset on exit); no `try/except` around `int(input(...))`; duplicate task titles share completion state because `task_completed` stores strings.
- Planned cleanup: remove unused `src/learnai` template scaffold, add JSON persistence, input validation, and Pytest checks.

## Author
**Yogesh Kshirsagar** — [GitHub](https://github.com/YogeshKshirsagar-2512)
