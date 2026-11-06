# TaskFlow

A simple task management web application built with Python, Flask, and SQLite.

## Project Overview

TaskFlow is a beginner-level web application designed to help users manage their daily tasks. The application allows users to create, view, edit, and organize tasks through a simple web interface.

This project was developed as a practical exercise to improve my understanding of Python, Flask, SQL, and web application development.

## Features

- Create new tasks
- View all tasks
- Edit existing tasks
- Store task data in an SQLite database
- Simple and user-friendly interface

## Technologies Used

- **Python** — application logic
- **Flask** — web framework
- **SQLite** — database
- **HTML** — page structure
- **CSS** — styling
- **Jinja2** — HTML templating
- **Git & GitHub** — version control

## Project Structure

```text
TaskFlow/
│
├── app.py
├── database.py
├── requirements.txt
├── .gitignore
├── README.md
│
└── templates/
    ├── add_task.html
    ├── base.html
    ├── edit_task.html
    └── index.html
```

## Installation & Setup

1. Clone the repository:

```bash
git clone https://github.com/bakyos/TaskFlow.git
```

2. Navigate to the project directory:

```bash
cd TaskFlow
```

3. Create a virtual environment:

```bash
python3 -m venv .venv
```

4. Activate the virtual environment:

**macOS / Linux:**

```bash
source .venv/bin/activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

Start the Flask application:

```bash
python app.py
```

Open your browser and navigate to:

```text
http://127.0.0.1:5000
```

## Future Improvements

- Add task completion status
- Implement task filtering and search
- Improve the user interface
- Add user authentication

## Author

**Bakytzhamal Sman**

GitHub: [@bakyos](https://github.com/bakyos)