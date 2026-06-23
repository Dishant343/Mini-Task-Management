# Mini Task Management System

## Project Overview

The Mini Task Management System is a web-based application developed using Flask and SQLite that helps teams and organizations manage tasks efficiently. The system allows users to create tasks, assign responsibilities, track task progress, manage comments, and maintain status history.

The application provides a centralized platform for monitoring task activities and improving productivity through organized task management.

---

## Features

### Dashboard

* View total tasks
* View pending tasks
* View tasks in progress
* View completed tasks
* View overdue tasks
* View high-priority tasks
* Display latest task records

### Task Management

* Create new tasks
* Assign tasks to team members
* Set task priorities
* Set due dates
* Categorize tasks

### Task List

* View all tasks
* Search tasks by title, assignee, or category
* Filter tasks by status
* Filter tasks by priority

### Task Details

* View complete task information
* Track assigned user
* View due date and category
* Monitor task status

### Status Management

* Update task status
* Track status changes
* Record status update history

### Comments Management

* Add task comments
* View comment history
* Track communication related to tasks

### Status History

* Maintain complete status transition records
* Record who updated the status
* Record update timestamps

---

## Technology Stack

### Backend

* Python
* Flask

### Database

* SQLite

### Frontend

* HTML
* CSS

### Development Environment

* Visual Studio Code

---

## Project Structure

MiniTaskManagement/

├── app.py

├── task.db

├── requirements.txt

├── README.md

├── templates/

│ ├── dashboard.html

│ ├── add_task.html

│ ├── task_list.html

│ └── task_detail.html

├── static/

└── screenshots/

---

## Database Design

### Tasks Table

Stores all task-related information.

Fields:

* id
* title
* description
* assigned_to
* created_by
* priority
* due_date
* category
* status
* created_at
* updated_at
* completed_at

### Comments Table

Stores comments related to tasks.

Fields:

* id
* task_id
* comment_message
* added_by
* created_at

### Status History Table

Stores task status updates.

Fields:

* id
* task_id
* old_status
* new_status
* changed_by
* changed_at

---

## Installation Steps

### Clone or Download Project

Place the project folder on your local machine.

### Install Dependencies

pip install flask

### Run Application

python app.py

### Open Browser

http://127.0.0.1:5000

---

## Workflow

1. Create a task.
2. Assign the task to a user.
3. Set priority and due date.
4. Track task progress.
5. Update task status.
6. Add comments and updates.
7. Monitor task history.
8. View dashboard analytics.

---

## Validation Implemented

* Task title is mandatory.
* Assigned user is mandatory.
* Due date is mandatory.
* Priority is mandatory.
* Duplicate active tasks are prevented.
* Status updates are recorded automatically.
* Comment history is maintained.

---

## Testing Performed

| Module               | Status |
| -------------------- | ------ |
| Dashboard            | Passed |
| Add Task             | Passed |
| Task List            | Passed |
| Search Functionality | Passed |
| Status Filter        | Passed |
| Task Detail View     | Passed |
| Status Update        | Passed |
| Comments Module      | Passed |
| Status History       | Passed |
| Database Operations  | Passed |

---

## Future Enhancements

* User Authentication
* Role-Based Access Control
* Email Notifications
* Task Attachments
* Advanced Reports
* Export to Excel/PDF
* Team Analytics Dashboard
* Cloud Database Integration

---

## Conclusion

The Mini Task Management System was successfully developed using Flask and SQLite. The application enables efficient task tracking, status monitoring, comment management, and productivity reporting through a simple and user-friendly interface. The project demonstrates practical implementation of web development, database management, and task management concepts.

---

## Author

Dishant Rathore

Internship Project Submission
