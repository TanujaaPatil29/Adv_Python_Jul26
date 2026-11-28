
# CampusHub ERP

## Project Overview
CampusHub ERP is a Python-based Enterprise Resource Planning system developed to manage college activities such as student records, faculty records, courses, and student enrollments.

## Features
- Student management (Add, View, Update, Delete)
- Faculty management (Add, View, Update, Delete)
- Course management (Add, View, Update, Delete)
- Student enrollment management
- JSON file storage
- SQLite database integration using SQLAlchemy
- Flask REST API
- Input validation and error handling
- Activity logging
- Unit testing
- Design patterns

## Technologies Used
- Python
- Flask
- SQLAlchemy
- SQLite
- JSON
- unittest
- Git and GitHub

## Project Structure
```text
CampusHubERP/
│
├── app/
│   ├── api/
│   ├── core/
│   ├── database/
│   ├── models/
│   ├── services/
│   └── utils/
│
├── data/
├── logs/
├── reports/
├── tests/
├── campushub.db
├── README.md
└── requirements.txt
```

## Installation

1. Clone the repository:
   `git clone <your-github-repository-url>`

2. Open the project folder.

3. Install dependencies:
   `py -m pip install -r requirements.txt`

## Running the Project

Run the application:
`py -m app.main`

## Running Unit Tests

Run:
`py -m unittest discover -s tests -v`

## Design Patterns
- **Singleton Pattern:** Ensures a single database instance.
- **Repository Pattern:** Centralizes database operations.
- **Factory Method Pattern:** Creates Student, Faculty, and Course objects.

## Testing
The project includes unit tests for student, faculty, course, and enrollment services.

## Developer
Developed as part of the Advanced Python ERP assignment.
