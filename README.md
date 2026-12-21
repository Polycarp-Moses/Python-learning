## Python-Learning
-My python learning journey towards QA automation
-Started learning python on 28 Sep 2026
-Course Title: Data with Baraa 
-Finished the 13-hour Data Python Course: 13 November 2026
-Completed an Object-Oriented Programming course (BroCodez)

## PROJECTS

## 01 - Number Guessing Game
A game where the computer picks a secret number and I try to guess it.

**Features**
- The computer picks a random number
- I keep guessing until I get it right
- Tells me if my guess is too high or too low
- Handles invalid input (like letters instead of numbers)

**What I used**
- The random module
- while loops
- if / elif / else

**How to run**
python 01_number_guessing_game.py

**What I learned**
- How to make a program repeat until a condition is met
- How to use random numbers
- How to check and handle user input

## 02 - Password Checker
A program that checks how strong a password is.

**Features**
- Checks the length of the password
- Checks for uppercase and lowercase letters
- Checks for numbers and symbols
- Tells me if the password is weak or strong

**What I used**
- Strings and string methods (isupper, islower, isdigit)
- Loops
- if / elif / else
- Functions

**How to run**
python 02_password_checker.py

**What I learned**
- How to loop through each character in a string
- How to use string methods to check text
- How to combine several conditions to make a decision

## 03 - BANK ACCOUNT SYSTEM

A command-line bank account program written in Python using object-oriented programming. 

**Features:**
- Check balance
- Deposit and withdraw money
- Refuses deposits and withdrawals that are zero or negative
- Refuses withdrawals that are larger than the balance
- Keeps a numbered transcation history
- Savings account that can add interest
- Menu that keeps running until you quit
- Handles invalid input without crashing

**What I used:**
- Classes and objects
- Inheritance ('SavingsAccount' extends 'Account') with 'super()'
- '__str__' for readable printing
- Lists, 'while' loops, 'if/elif/else'
- 'try/except' for input errors
- f-string formatting for money

**How to run it::**
'python 03_bank_account.py'

**What I learned:**
A method that should change an object must update 'self', not just 'return' a value. I also learned to keep the rules inside the class so the menu only calls methods. 

## 04 - Expense Tracker
A program that records expenses and remembers them after you close it, by saving to a file.

**Features**
- Add an expense (item, cost, category)
- Show all expenses
- Show total spent
- Saves to expenses.txt and loads it when the program starts
- Rejects zero or negative costs and invalid input

**What I used**
- Two classes: Expense and ExpenseTracker (the tracker "has" expenses: composition)
- Lists, loops and enumerate
- Reading and writing files
- try/except for bad input

**How to run**
python 04_expense_tracker.py

**What I learned**
- The difference between "is-a" (inheritance) and "has-a" (composition)
- How to save data to a file and load it back
- Using strip() and split() to turn text into usable data


## 05 - To-Do List App
A command-line to-do list that remembers your tasks after you close it.

**Features**
- Add a task with a title, priority number and category
- Show all tasks, numbered, with [ ] or [X] for done
- Mark a task as done, or delete it, by its number
- Saves to tasks.txt when you quit and loads it when the program starts
- Handles empty titles, wrong numbers and invalid input

**What I used**
- Two classes: Task and TaskFolder (the folder "has" tasks: composition)
- __str__ to display a task
- Lists, loops, enumerate and a menu loop
- Reading and writing files, try/except

**How to run**
python 05_to_do_list.py

**What I learned**
- A file stores text, so values like True must be converted back (parts[2] == "True")
- Calling a method needs brackets, or nothing happens
- Use the variable you calculated, not a hard-coded value

## 06 - Contact Book
A command-line contact book that remembers contacts after you close it, by saving to a file.

**Features**
- Add a contact (name, phone, email)
- Show all contacts, sorted A to Z with letter headings
- Search a contact by name (ignores capital letters)
- Delete a contact
- Saves to contacts.txt on quit and loads it when the program starts
- Checks for an empty name, a bad email and a bad phone number

**What I used**
- Two classes: Contact and ContactBook (the book "has" contacts: composition)
- sorted() with a lambda to sort by name
- A found flag, break, and loops
- Reading and writing files with a | separator
- A menu with while True, if/elif/else

**How to run**
python 06_Contact_book.py

**What I learned**
- A program's list is temporary memory, and a file is permanent memory
- Save turns objects into text, and load turns text back into objects
- Phone numbers should stay as text so the leading 0 is not lost
- Using "or" and "and" correctly in validation
- Finishing a project mostly on my own