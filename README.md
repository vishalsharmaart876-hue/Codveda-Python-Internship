# Codveda Technology – Python Development Internship

## About This Repository

This repository contains six Python projects developed as part of the Codveda Technology Python Development Internship.

The projects cover three levels of Python programming:

. Level 1 – Basic
. Level 2 – Intermediate
. Level 3 – Advanced

Each project focuses on practical Python programming concepts, problem-solving, and implementation of the assigned internship tasks.

# Level 1 – Basic

## 1. Simple Calculator

--->>Description:

A basic calculator developed using Python functions to perform mathematical operations.

**Features:**
- Addition
- Subtraction
- Multiplication
- Division
- Handles division by zero.
- Takes input from the user.

**Concepts Used:**
- Python Functions
- Conditional Statements
- User Input
- Arithmetic Operators

**How to Run:**

```bash
cd Level_1_Basic/Task_1_Calculator
py calculator.py
```

## 2. Number Guessing Game

**Description:**

A Python-based number guessing game in which the user tries to guess a randomly generated number.

**Features:**
- Generates a random number.
- Takes guesses from the user.
- Provides hints to help the user.
- Tracks guessing attempts.

**Concepts Used:**
- Random Module
- While Loop
- Conditional Statements
- User Input

**How to Run:**

```bash
cd Level_1_Basic/Task_2_Number_Guessing
py guessing_game.py
```

---

# Level 2 – Intermediate

## 3. To-Do List Application

**Description:**

A command-line To-Do List application that allows users to manage their daily tasks.

**Features:**
- Add new tasks.
- View all tasks.
- Delete tasks.
- Mark tasks as completed.
- Store tasks using JSON.
- Handles invalid inputs and file errors.

**Concepts Used:**
- Python Functions
- JSON Module
- File Handling
- Lists and Dictionaries
- Exception Handling

**How to Run:**

```bash
cd Level_2_Intermediate/Task_1_ToDo_List
py todo.py
```

## 4. API Integration – Weather Application

**Description:**

A Python application that interacts with external APIs to fetch and display weather information for a selected city.

**Features:**
- Uses the Requests library to make GET requests.
- Fetches city coordinates using the Open-Meteo Geocoding API.
- Retrieves current weather information.
- Displays temperature, humidity, and wind speed.
- Parses JSON responses.
- Handles failed API requests and invalid responses.

**Technologies Used:**
- Python
- Requests Library
- Open-Meteo API
- JSON

**Installation:**

```bash
py -m pip install requests
```

**How to Run:**

```bash
cd Level_2_Intermediate/Task_3_API_Integration
py main.py
```

---

# Level 3 – Advanced

## 5. File Encryption and Decryption

**Description:**

A Python application that encrypts and decrypts files using the Fernet encryption method.

**Features:**
- Generates an encryption key.
- Encrypts files.
- Decrypts encrypted files.
- Restores the original file content.
- Handles file-related and encryption errors.

**Technologies Used:**
- Python
- Cryptography Library
- Fernet Encryption
- File Handling

**Installation:**

```bash
py -m pip install cryptography
```

**How to Run:**

```bash
cd Level_3_Advanced/Task_2_Encryption
py encryption.py
```

**Important Security Note:**

The generated `secret.key` file is required for decryption. Keep it secure and never upload your private encryption key to a public GitHub repository.

## 6. N-Queens Problem

**Description:**

A Python implementation of the N-Queens problem using a backtracking algorithm.

The objective is to place N queens on an N × N chessboard so that no two queens attack each other.

**Features:**
- Represents the chessboard using a 2D array.
- Places queens one by one in safe positions.
- Checks column and diagonal constraints.
- Uses backtracking to find valid solutions.
- Displays all possible solutions.

**Concepts Used:**
- Two-Dimensional Arrays
- Backtracking Algorithm
- Recursion
- Conditional Statements
- Problem Solving

**How to Run:**

```bash
cd Level_3_Advanced/Task_3_N_Queens
py n_queens.py
```

# Learning Outcomes

Through these projects, I practised:

- Python programming fundamentals.
- Functions and modular programming.
- Conditional statements and loops.
- File handling and JSON storage.
- Working with external APIs.
- Exception and error handling.
- Encryption and decryption.
- Recursion and backtracking.
- Problem-solving and logical thinking.


# Internship Information

**Organization:** Codveda Technology

**Internship Domain:** Python Development

**Internship Level:** Basic, Intermediate and Advanced

**Projects Completed:** 6


