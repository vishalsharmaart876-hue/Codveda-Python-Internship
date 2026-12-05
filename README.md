# Codveda Technology – Python Development Internship

This repository contains my Python projects completed as part of the **Codveda Technology Python Development Internship**.

I selected and completed two tasks from each level: Basic, Intermediate, and Advanced.

##  Project Structure

Codveda_Python_Internship/
│
├── Level_1_Basic/
│   ├── Task_1_Calculator/
│   │   └── calculator.py
│   └── Task_2_Number_Guessing/
│       └── guessing_game.py
│
├── Level_2_Intermediate/
│   ├── Task_1_ToDo_List/
│   │   ├── todo.py
│   │   └── tasks.json
│   └── Task_3_API_Integration/
│       ├── main.py
│       └── requirements.txt
│
├── Level_3_Advanced/
│   ├── Task_2_Encryption/
│   │   ├── encryption.py
│   │   └── requirements.txt
│   └── Task_3_N_Queens/
│       └── n_queens.py
│
├── README.md
└── .gitignore


## 🟢 Level 1 – Basic Tasks

### 1. Simple Calculator
- Performs addition, subtraction, multiplication, and division.
- Uses functions and conditional statements.
- Handles division by zero and invalid choices.

**Run:**
```bash
py calculator.py
```

### 2. Number Guessing Game
- Generates a random number.
- Allows the user to guess the number.
- Provides hints to help the user.
- Tracks the guessing attempts.

**Run:**
```bash
py guessing_game.py
```

## 🟡 Level 2 – Intermediate Tasks

### 3. To-Do List Application
- Add new tasks.
- View saved tasks.
- Mark tasks as completed.
- Delete tasks.
- Stores tasks using JSON.

**Run:**
```bash
py todo.py
```

### 4. API Integration – Weather Application
- Uses the Python Requests library.
- Fetches weather data using the Open-Meteo API.
- Searches for city coordinates.
- Displays temperature, humidity, and wind speed.
- Handles invalid cities and API errors.

**Install dependency:**
```bash
py -m pip install requests
```

**Run:**
```bash
py main.py
```

## 🔴 Level 3 – Advanced Tasks

### 5. File Encryption and Decryption
- Uses the Fernet encryption method.
- Generates a secret encryption key.
- Encrypts files.
- Decrypts encrypted files.
- Handles file and decryption errors.

**Install dependency:**
```bash
py -m pip install cryptography
```

**Run:**
```bash
py encryption.py
```

**Note:** The secret key is excluded from GitHub using `.gitignore`.

### 6. N-Queens Problem
- Represents the chessboard using a 2D array.
- Uses the backtracking algorithm.
- Checks rows, columns, and diagonals.
- Displays all possible valid solutions.
- Counts the total number of solutions.

**Run:**
```bash
py n_queens.py
```

## 🛠️ Technologies Used

- Python
- JSON
- Requests Library
- Open-Meteo API
- Cryptography (Fernet)
- Backtracking Algorithm
- Git and GitHub

## 🎯 Learning Outcomes

Through these projects, I practiced:

- Python programming fundamentals.
- Functions and conditional statements.
- Loops and data structures.
- File handling and JSON storage.
- Working with external APIs.
- Exception handling.
- Encryption and decryption.
- Recursion and backtracking.
- Version control using Git and GitHub.

## 👨‍💻 Internship Information

**Organization:** Codveda Technology  
**Domain:** Python Development  
**Internship:** Python Development Internship

---

Thank you to Codveda Technology for providing this learning opportunity.