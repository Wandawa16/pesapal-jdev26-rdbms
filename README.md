# Pesapal JDEV26 – Mini RDBMS

This project is a simple relational database management system implemented from scratch in Python.  
It supports table creation, CRUD operations, primary and unique constraints, basic indexing, joins, and an interactive SQL-like REPL.  
A small Flask web app demonstrates real-world CRUD usage.

## Features
- SQL-like interface
- In-memory storage engine
- Primary key & unique constraints
- Hash-based indexing
- INNER JOIN support
- Interactive REPL
- Flask CRUD demo app

## Design Decisions
- In-memory storage chosen to focus on data modeling and query execution
- Hash-based indexes provide O(1) lookups
- Minimal SQL grammar keeps scope manageable
- JOIN implemented using nested-loop for clarity

## Limitations
- No disk persistence
- No transactions
- No query optimizer
- Limited SQL grammar

## Running

```bash
pip install -r requirements.txt
python -m rdbms.repl
python webapp/app.py
