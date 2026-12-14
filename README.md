## Python-Learning
-My python learning journey towards QA automation
-Started learning python on 28 Sep 2026
-Course Title: Data with Baraa 
-Finished the 13-hour Data Python Course: 13 November 2026

## PROJECTS
## - BANK ACCOUNT SYSTEM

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