# HabitForge

#### Video Demo: [https://youtu.be/sLSfFLTNixQ](https://youtu.be/sLSfFLTNixQ)
#### Description:

HabitForge is a **habit tracking web application** built using **Flask**, **SQLite**, **Bootstrap**, and the **CS50 Library for SQL**.
It is designed to help users build consistent routines by providing an organized, daily checklist of their personal habits.

The app is meant to be minimal yet effective — users can log in, track their habits, set priorities, and mark them complete for the day.
The system automatically resets completions each day, encouraging repeated engagement and discouraging “set it and forget it” behavior.

The main goals of this project were:
1. To create a **full-stack web app** that manages user-specific data.
2. To practice **database design** and linking tables through foreign keys.
3. To implement **CRUD functionality** (Create, Read, Update, Delete) in a structured way.
4. To apply **Bootstrap** for styling so the app looks clean and professional without requiring advanced CSS skills.

Styling choices, such as selecting the most suitable Bootstrap classes and ensuring proper alignment of buttons and forms, were made with the assistance of **ChatGPT**.

---

## Features Overview

### User Accounts
- Secure login and registration using hashed passwords.
- Session handling so users remain logged in until they choose to log out.
- Each user only sees their own data.

### Habits
- Add habits with a descriptive name and a priority level.
- Edit habits to change their name or adjust their priority.
- Delete habits with confirmation prompts to prevent mistakes.
- Priority levels are color-coded for quick visual scanning:
  - **High** → Red background in the priority column.
  - **Medium** → Yellow background.
  - **Low** → Green background.
- Track streaks for each habit to encourage consistency:
  - A streak shows how many days in a row a habit has been completed.
  - Missing a day resets the streak to zero.
  - This feature motivates users to keep up their habits daily.

### Completions
- Click “Complete” to mark a habit as done for today.
- Status resets automatically every day.
- This keeps the habit tracking truly daily, avoiding false impressions of progress.

## Files in the Project
- `app.py` – Flask application with all routes and initialization.
- `habits.db` – SQLite database file.
- `schema.sql` – SQL commands for creating tables.
- `templates/` – HTML templates:
  - `layout.html` – Base Bootstrap layout.
  - `index.html` – Displays all habits with color-coded priorities.
  - `login.html`, `register.html` – Authentication pages.
  - `add.html`, `edit.html` – Forms for adding and editing habits.
- `helpers.py` – Contains helper functions like `login_required`.
- `static/` – Optional custom CSS.
- `README.md` – This documentation.

## Design Choices
- **CS50 SQL Library** was chosen to simplify database interaction, allowing for cleaner and more readable code while still keeping SQL syntax explicit.
- **Bootstrap** was used for a quick and effective way to achieve responsive, visually appealing layouts without writing custom CSS from scratch.
- **Color-coded priority levels** improve usability by making important tasks stand out immediately without requiring users to read text labels.
- **Daily reset of completions** ensures that the app focuses on consistent daily behavior, a core principle of habit building.
- **Simple forms** reduce user friction and make the process of adding or updating habits quick and intuitive.
- **Confirmation prompts for deletions** prevent accidental loss of data, which is important in a productivity tool.


## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/AUOzcelik/HabitForge.git
   cd habitforge
   ```
2. Make sure you have Python 3 installed.

3. Install dependencies:
   ```bash
   pip install flask cs50
   ```
4. Set up the database:
   ```bash
   sqlite3 habits.db < schema.sql
   ```
5. Set Flask environment variables:
   (For Mac/Linux)
   ```bash
   export FLASK_APP=app.py
   export FLASK_DEBUG=1
   ```
   (For Windows Powershell)
   ```bash
   set FLASK_APP=app.py
   set FLASK_DEBUG=1
   ```
6. Run the app:
   ```bashOpen the link provided in the terminal in your browser.
   flask run
   ```
7. Open the link provided in the terminal in your browser.

## Database Schema

```SQL
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    hash TEXT NOT NULL
);

CREATE TABLE habits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    priority TEXT NOT NULL,
    FOREIGN KEY(user_id) REFERENCES users(id)
);

CREATE TABLE completions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    habit_id INTEGER NOT NULL,
    date TEXT NOT NULL,
    FOREIGN KEY(habit_id) REFERENCES habits(id)
);

```

## Future Improvements
- Add a statistics dashboard.
- Provide a calendar view of past completions.
- Enable drag-and-drop reordering of habits.
- Implement email or in-app reminders for high-priority tasks.

## Acknowledgements
The authentication logic and database handling draw inspiration from the **CS50 Finance** problem set, ensuring familiarity with proven approaches.

Styling decisions — such as choosing appropriate Bootstrap classes, ensuring form alignment, and creating an intuitive layout — were refined with the help of **ChatGPT**.

This project represents not only the technical skills gained from CS50 (such as SQL queries, Flask routing, and secure authentication) but also the application of **user-centered design principles**, ensuring the end product is both functional and enjoyable to use.

