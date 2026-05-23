# Library Management System
**PRG1406 — Advanced Programming (Python and C) | Group Assignment 1**

## What the Program Does
A console-based Library Management System that lets a user register two books,
simulates a member check-out interaction, and prints a full summary.

## Classes

### LibraryItem (Parent)
- Attributes: title, year, price, is_available
- Magic methods: __str__, __eq__
- Decorator: @classmethod get_item_count()
- Methods: checkout(), return_item()

### Book(LibraryItem) (Child)
- Extra attributes: author, pages, genre
- Extra method: reading_time_hours()
- Decorator: @staticmethod is_classic(year)
- Calls super().__init__() to initialise parent

## How to Run
```bash
python library_system.py
```

## Requirements Covered
- All four data types: str, int, float, bool
- Input validation with while loop and try/except
- Inheritance with parent and child class
- Magic methods: __str__ and __eq__
- Decorators: @classmethod and @staticmethod