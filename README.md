# 📝 Task Manager System

**Task Manager** is a **console application** built in Python that goes beyond a simple to-do list.  
It features **smart task categorization**, **priority levels**, **persistent storage**, and **advanced case handling** to make it practical, reliable, and user-friendly.  
Organize your **Study** and **Shopping** tasks with smart deadline tracking, automatic detection of overdue and daily tasks, and stay motivated with built-in inspirational quotes.  

---

## 🚀 Features
- **Categories**:  
  - `Study` → Subjects (Math, Physics, etc.)  
  - `Shopping` → Grocery, Stationary, Personal  
- **Task Management**:  
  - Add / View / Delete tasks  
  - Mark tasks as done ✅  
  - View **past due** tasks 📅  
  - View tasks **due today** 📆  
- **Priority Levels**: `HIGH`, `AVERAGE`, `LOW`  
- **Deadline Tracking** and alerts for overdue/daily tasks  
- **Persistent Storage** using JSON files 📂  
- **Motivational Quotes** when you complete tasks ✨  

---

## 🔍 Handled Cases & Logic Details
This project includes robust logic to handle special cases for a smooth user experience:
- **Mark as Done**:
 - Lists all tasks (complete ✅ and incomplete ❌).
  - If all tasks are already marked as done, it automatically returns to the **task operations submenu** instead of waiting for further input.
- **Delete Task**:
  - Prevents deletion if there are no tasks in the selected category.
- **Add Task**:
  - Rejects adding a task with the same name in the same category.
- **Deadline Validation**:
  - Ensures deadline format is `MM-DD-YYYY`. If invalid, skips deadline instead of crashing.
- **Delayed Tasks**:
  - Skips tasks without deadlines or with invalid date formats.
- **Today Dashboard**:
  - Displays only tasks due today and not yet completed.

---

## 📂 Project Structure
TaskManagerSystem/
- │── taskpilot.py # Main application
- │── study.json # Data for study category
- │── shopping.json # Data for shopping category
- │── README.md # Project documentation


---

## 🎯 How to Run
1. Download or clone this repository.
2. Open `taskpilot.py` in your IDE or code editor.
3. Run the file with Python:
   ```bash
   python taskpilot.py
## 🤝 Contribution
Feel free to fork this repository, suggest improvements, or use it as a base for your own task management app.

---

## 🙋‍♀ Author
**Sama Amer**

- 💼 LinkedIn: [linkedin.com/in/sama-amer-644179364](https://www.linkedin.com/in/sama-amer-644179364)

- 💻 GitHub: [github.com/sama-amer412](https://github.com/sama-amer412)

---

