# Calculator_by_Def-function

🧮 User-Defined Calculator in Python
📌 Overview

This is a simple command-line calculator built in Python that performs basic arithmetic operations based on user input.

It allows users to:

Enter two numbers

Choose an operation

Get the result instantly

⚙️ Features

Addition

Subtraction

Multiplication

Division (with zero-division handling)

Menu-driven input system

Beginner-friendly structure

🛠️ Requirements

Python 3.x
(No external libraries required)

🚀 How to Run

Save the file as:

user defined calculator.py

Open terminal / command prompt

Run:

python "user defined calculator.py"
🧠 How It Works (Process)
1. User Input
num_1 = float(input("Enter the first number: "))
num_2 = float(input("Enter the second number: "))

Takes two numbers from the user

Converts input into float for decimal support

2. Operation Selection
print("Enter 1 for Addition")
print("Enter 2 for Subtraction")
print("Enter 3 for Multiplication")
print("Enter 4 for Division")

Displays menu options

User selects operation using numbers (1–4)

3. Function Execution
calculator(num_1, num_2, operation)

Calls main calculator function

Passes numbers and operation choice

4. Conditional Logic

Inside the function:

"1" → Addition

"2" → Subtraction

"3" → Multiplication

"4" → Division

👉 Process:

Match operation → Execute corresponding logic → Print result

5. Division Safety Check
if b != 0:

Prevents division by zero error

Displays error message if invalid

6. Error Handling

Invalid operation → shows error message

Division by zero → handled safely

💬 Example Run
Enter the first number: 10
Enter the second number: 5

SELECT AN OPERATION:
1 → Addition
2 → Subtraction
3 → Multiplication
4 → Division

Enter the operator: 3

Output:
50
⚠️ Limitations

No loop (runs once and exits)

No advanced operations (power, modulus, etc.)

Minimal input validation

🔮 Improvements You Should Make (Important)

Straight truth — this code works, but it’s not clean or scalable.

Fix these:

❌ Current Issue

Functions are defined inside conditions (bad practice)

Using global variables (num_1, num_2) inside function

✅ Better Approach

Define functions outside

Use parameters properly

Add loop for continuous usage

🚀 Suggested Upgrades

Add while loop for continuous calculator

Add more operations:

Modulus (%)

Power (**)

Build GUI (Tkinter)

Convert into web app

📄 License

Free for learning and personal use.
