Library Management System
Project Overview

This is a simple Python-based Library Management System that allows users to manage books through a command-line interface. The system supports basic operations such as adding books, viewing available books, searching, borrowing, and returning books.

⚙️ Features
➕ Add new books with title, author, and quantity
📖 View all available books
🔍 Search books by title
📕 Borrow books (reduces quantity)
📗 Return books (increases quantity)
❌ Input validation for quantity
🛠️ Technologies Used

Python 3

Basic data structures (lists & dictionaries)
Command Line Interface (CLI)

---->Project Structure
Library-Management-System/
│── books =[].py
│── requirements.txt
│── README.md

------->How to Run the Project
Open terminal in the project folder
Run the Python file:
python main.py

-----> Example Workflow
===== Library Management System =====
1. Add Book
2. View Books
3. Search Book
4. Borrow Book
5. Return Book
6. Exit

--------->Security Analysis Summary
No external dependencies used, reducing dependency vulnerabilities
Input validation implemented for quantity field
Data is stored in-memory (not persistent)
No authentication system implemented
Suitable for academic demonstration purposes only

-------.Limitations
Data is not saved after program exits
No database integration
No user login system
Works only in terminal (no GUI)

------>Author
Adeel Abbas (058)
Areesha Imran (015)
Student Project – Library Management System