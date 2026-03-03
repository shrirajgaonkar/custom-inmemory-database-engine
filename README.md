# 🚀 Custom In-Memory Database Engine

A SQL-like in-memory database engine built from scratch in Python, featuring modular architecture, custom query parsing, and hash-based indexing for optimized query execution.

This project demonstrates understanding of:

- Database internals
- Query parsing and execution
- Data structures (hash maps for indexing)
- Algorithmic complexity optimization
- System design principles

---

## 🧠 Project Overview

This database engine simulates core relational database functionality entirely in memory without relying on external database systems.

It supports SQL-like CRUD operations and implements hash-based indexing to optimize conditional queries.

The system includes:

- Custom SQL parser using regular expressions
- Execution engine
- Table abstraction layer
- Hash-based indexing mechanism
- CLI interface
- Whitebox test coverage

---

## ⚙️ Architecture

custom-inmemory-database-engine/
│
├── engine/
│   ├── database.py      # Database container for tables
│   ├── table.py         # Table abstraction & indexing logic
│   ├── parser.py        # SQL-like query parser
│   └── executor.py      # Query execution layer
│
├── tests/
│   └── test_engine.py   # Whitebox tests
│
├── main.py              # Interactive CLI
└── README.md

### Core Components

1️⃣ Database Layer  
Manages table creation and retrieval.

2️⃣ Table Layer  
Handles:
- Row storage
- CRUD operations
- Index creation
- Index rebuilding
- Query optimization logic

3️⃣ Parser  
Uses regular expressions to convert SQL-like strings into structured commands.

4️⃣ Executor  
Routes parsed commands to appropriate database operations.

---

## 🛠 Supported Queries

### Create Table
CREATE TABLE users (id, name, age);

### Insert
INSERT INTO users VALUES (1, 'John', 25);

### Select
SELECT * FROM users;
SELECT * FROM users WHERE age = 25;

### Update
UPDATE users SET age = 30 WHERE id = 1;

### Delete
DELETE FROM users WHERE id = 1;

### Create Index
CREATE INDEX ON users (age);

---

## 🚀 Query Optimization (Key Feature)

The engine supports hash-based indexing for conditional queries.

### Without Index
SELECT * FROM users WHERE age = 25;

Performs a full table scan.

Time Complexity:
O(n)

---

### With Index
CREATE INDEX ON users (age);
SELECT * FROM users WHERE age = 25;

Uses hash lookup.

Average Time Complexity:
O(1)

---

### Optimization Impact

- Reduces lookup time significantly for large datasets
- Demonstrates practical use of hash maps for database indexing
- Shows difference between linear scan vs indexed lookup
- Illustrates real-world database optimization concepts

---

## 🧪 Example Execution

db > CREATE TABLE users (id, name, age);
Table 'users' created.

db > INSERT INTO users VALUES (1, 'John', 25);
Row inserted.

db > SELECT * FROM users WHERE age = 25;
[Performing Full Table Scan]
[{'id': '1', 'name': 'John', 'age': '25'}]

db > CREATE INDEX ON users (age);
[Index created on column 'age']

db > SELECT * FROM users WHERE age = 25;
[Using Hash Index on 'age']
[{'id': '1', 'name': 'John', 'age': '25'}]

---

## 🧪 Running the Project

Start Interactive CLI:

python main.py

Run Tests:

python tests/test_engine.py

---

## 📈 Time Complexity Summary

Operation                Without Index     With Index
------------------------------------------------------
SELECT with WHERE       O(n)              O(1) average
INSERT                  O(1)              O(1)
UPDATE                  O(n)              O(n)
DELETE                  O(n)              O(n)

---

## 🎯 Learning Outcomes

This project demonstrates:

- Internal working of relational databases
- Query parsing logic
- Data structure-driven optimization
- Complexity tradeoffs
- Clean modular system design
- Whitebox testing

---

## 🔮 Future Improvements

- B-Tree based ordered indexing
- ORDER BY support
- LIMIT clause support
- Disk persistence
- Query planner & cost estimation
- Multi-condition WHERE support
- Transaction support

---

## 📌 Why This Project Matters

This project was built to understand how real databases:

- Store data internally
- Execute queries
- Optimize lookups
- Use indexing strategies

It simulates core concepts found in systems like MySQL and PostgreSQL in a simplified educational form.