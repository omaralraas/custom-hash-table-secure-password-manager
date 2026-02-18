#  Custom Hash Table-Based Secure Password Manager

##  Project Overview

This project is a secure command-line password manager built entirely using a custom-implemented hash table data structure. No built-in Python dictionaries or hash maps were used in the core implementation.

The system demonstrates deep understanding of:

- Hash tables
- Collision resolution strategies
- Linked lists
- Open addressing
- Dynamic resizing
- Amortized complexity
- Cryptographic hashing
- Secure data handling

---

##  Data Structures Implemented

### 1️ Separate Chaining
- Collision handling using linked lists
- Each bucket stores a linked list of nodes
- Supports dynamic resizing

### 2️ Open Addressing (Linear Probing)
- Collision handling using linear probing
- Demonstrates clustering effects
- Supports dynamic resizing

---

##  Security Features

- Salt generation using `os.urandom`
- Password hashing using SHA-256
- Password verification mechanism
- Optional symmetric encryption support using Fernet

Passwords are never stored in plaintext.

---

##  Benchmarking Features

The project measures:

- Execution time
- Collision count
- Resize count
- Load factor growth
- Average chain length (for separate chaining)

This allows comparison between:

- Separate Chaining
- Linear Probing

---

##  How to Run

### Run the Password Manager

```bash
python main.py
