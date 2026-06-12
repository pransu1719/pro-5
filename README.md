<!-- Banner -->
<div align="center">

# 🏢✨ Employee Management System ✨🏢

### *A Python OOP Project*

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OOP](https://img.shields.io/badge/Concept-OOP-FF6B6B?style=for-the-badge)
![Inheritance](https://img.shields.io/badge/Feature-Inheritance-4ECDC4?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)

</div>

---

## 🌈 About The Project

> A **console-based Employee Management System** built using **Python Object-Oriented Programming** concepts. This project demonstrates the power of **Inheritance**, **Encapsulation**, and **Polymorphism** through a real-world use case!

---

## 🎯 Features

| 🔷 Feature | 📝 Description |
|---|---|
| 👤 **Create Person** | Add a basic person with name & age |
| 💼 **Create Employee** | Add employee with ID & salary |
| 🧑‍💼 **Create Manager** | Add manager with department info |
| 📋 **Show Details** | Display info for any entity |
| 🚪 **Exit** | Safely exit the system |

---

## 🏗️ Class Hierarchy

```
        🧑 Person
           │
           ▼
      💼 Employee  (inherits Person)
           │
           ▼
      🧑‍💼 Manager  (inherits Employee)
```

### 📦 Class Overview

**`Person`** 🟦
- `name` — Person's name
- `age` — Person's age
- `show()` — Displays person details

**`Employee`** 🟩 *(extends Person)*
- `emp_id` — Employee ID
- `salary` — Employee salary
- `show()` — Displays employee details (calls `super().show()`)

**`Manager`** 🟨 *(extends Employee)*
- `department` — Manager's department
- `show()` — Displays manager details (calls `super().show()`)

---

## 🖥️ Program Screenshots

### 📸 System in Action

![Employee Management System Demo](screenshot.png)

> *The system running with Person, Employee & Manager creation*

---

## 🚀 How to Run

```bash
# Clone or download the project
git clone <your-repo-link>

# Navigate to the project folder
cd employee-management-system

# Run the program
python pro_5.py
```

---

## 📋 Menu Options

```
╔══════════════════════════════════════════╗
║  Python OOP Project: Employee Management ║
║  ----------------------------------------║
║   1. 👤 Create a Person                  ║
║   2. 💼 Create an Employee               ║
║   3. 🧑‍💼 Create a Manager                 ║
║   4. 📋 Show Details                     ║
║   5. 🚪 Exit                             ║
╚══════════════════════════════════════════╝
```

---

## 💡 OOP Concepts Used

- 🔷 **Classes & Objects** — Person, Employee, Manager
- 🔶 **Inheritance** — Multi-level inheritance chain
- 🔴 **Method Overriding** — `show()` overridden at each level
- 🟢 **`super()`** — Calling parent class methods
- 🟣 **Encapsulation** — Data stored inside class instances

---

## 📁 Project Structure

```
📂 employee-management-system/
│
├── 📄 pro_5.py          ← Main Python file
├── 🖼️  screenshot.png    ← Program output screenshot
└── 📖 README.md         ← You are here!
```

---

## 👨‍💻 Sample Output

```
Python OOP Project: Employee Management System---
Choose an operation
Create a Person
Create an Employee
Create a Manager
Show details
Exit

Enter your choice: 1
Enter name: Om
Enter age: 14
Person create with name: Om
Person create with age: 14
```

---

<div align="center">

### 🌟 Made with ❤️ using Python OOP 🌟

*Happy Coding! Keep Learning! 🚀*

</div>
