# AlgebraCoach – Ontology-Guided Algebra Tutor

## Project Overview

AlgebraCoach is a Python-based interactive algebra tutoring application that helps students learn and practise solving linear equations.

The application uses an OWL ontology to represent mathematical questions, learning skills, and prerequisite relationships. It provides interactive exercises, hints, answer validation, progress tracking, and skill progression.

## Features

- **Ontology-Based Learning:** Uses an OWL ontology to represent algebra questions and learning skills.
- **Interactive Practice:** Students solve linear equations through a web-based interface.
- **Three Learning Levels:**
  - Addition equations
  - Multiplication equations
  - Two-step equations
- **Hint System:** Provides hints to guide students through problems.
- **Answer Validation:** Checks answers using Python's Fraction module.
- **Progress Tracking:** Tracks correct answers, attempts, and mastered skills.
- **Skill Unlocking:** Requires two consecutive correct answers without hints or errors to master a skill and unlock the next level.
- **Reset Functionality:** Allows students to restart their learning session.

## Technologies Used

- Python
- RDFLib
- OWL Ontology
- HTML
- CSS
- HTTP Server
- Unittest

## Project Structure

```text
AlgebraCoach/
│
├── tutor.py
├── test_tutor.py
├── test_results.txt
├── requirements.txt
├── algebra.owl
└── README.md
```

## Installation

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd AlgebraCoach
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

Start the application using:

```bash
python tutor.py
```

Open your browser and visit:

```text
http://127.0.0.1:8765
```

The AlgebraCoach interface will appear in your browser.

## Running Tests

Run the following command to execute the unit tests:

```bash
python -m unittest -v test_tutor.py
```

### Test Results

All 10 unit tests passed successfully.

The tests cover:

- Ontology validation
- Correct answer handling
- Incorrect answer handling
- Invalid input handling
- Hint functionality
- Recovery after incorrect answers
- Skill unlocking
- Completion of all learning levels
- Negative number equations
- Session reset functionality

**Test Status: 10/10 PASSED**

## Learning Progression

The application follows three learning stages:

| Level | Topic |
|---|---|
| 1 | Addition Equations |
| 2 | Multiplication Equations |
| 3 | Two-Step Equations |

Students must demonstrate consistent understanding before progressing to the next skill.

## How It Works

1. The application loads the algebra OWL ontology.
2. It selects an appropriate question based on the student's current skill.
3. The student enters an answer.
4. The system validates the answer mathematically.
5. Feedback and explanations are provided.
6. Student progress is updated.
7. Mastered skills unlock the next learning level.

## Author

Developed as an ontology-based intelligent tutoring system project.

## License

This project is intended for educational and academic purposes.
