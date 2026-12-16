<h1 align="center">🎓 AlgebraCoach</h1>

<p align="center">
  <b>An ontology-guided tutoring system for practising linear equations</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.8%2B-blue" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/rdflib-7.x-green" alt="rdflib 7.x">
  <img src="https://img.shields.io/badge/tests-10%20passing-brightgreen" alt="Tests passing">
  <img src="https://img.shields.io/badge/ontology-OWL-orange" alt="OWL ontology">
</p>

---

## 📖 Table of Contents

1. [Overview](#1-overview)
2. [Features](#2-features)
3. [How It Works](#3-how-it-works)
4. [Project Structure](#4-project-structure)
5. [Getting Started](#5-getting-started)
6. [Usage Guide](#6-usage-guide)
7. [Running the Tests](#7-running-the-tests)
8. [Extending the Project](#8-extending-the-project)
9. [Limitations](#9-limitations)
10. [License](#10-license)

---

## 1. Overview

**AlgebraCoach** is a small adaptive tutor that teaches students how to solve linear equations step by step.

Instead of hard-coding the lesson order, the curriculum is described in an **OWL ontology** (`algebra.owl`) that is loaded and queried with [rdflib](https://rdflib.readthedocs.io/). The tutor reads the skills, prerequisites and questions from this knowledge graph and decides what the student should practise next.

The app runs in the browser and needs only Python's standard library for the web server.

---

## 2. Features

| Feature | Description |
|---|---|
| 🧠 **Ontology-driven curriculum** | Skills, prerequisites and questions are stored in `algebra.owl`. |
| 🔒 **Prerequisite checking** | A skill unlocks only after all of its required skills are mastered. |
| ✅ **Mastery tracking** | Two correct answers in a row, with no hints or mistakes, master a skill. |
| 💡 **Hints & explanations** | Students can ask for a hint and get a worked explanation after a correct answer. |
| 🔢 **Flexible input** | Accepts integers (`4`), fractions (`3/2`) and decimals (`1.5`). |
| 📊 **Progress panel** | Each skill shows as *Locked*, *In progress* or *Mastered*. |
| 🔄 **Reset** | Restart the session at any time. |

---

## 3. How It Works

### 3.1 The Ontology

Namespace: `https://example.org/algebracoach#`

| Element | Type | Purpose |
|---|---|---|
| `Skill` | Class | A topic the student can master |
| `Question` | Class | A practice equation |
| `assesses` | Object property | Question → the Skill it tests |
| `requires` | Object property | Skill → its prerequisite Skill |
| `coefficient`, `constant`, `rhs` | Datatype properties | Define the equation `coefficient·x + constant = rhs` |
| `prompt`, `hint`, `explanation` | Datatype properties | Text shown to the student |

### 3.2 Skills and Curriculum

The three skills form a prerequisite chain:

```
Additive equations  →  Multiplicative equations  →  Two-step equations
    x + b = c                 ax = c                    ax + b = c
```

The ontology contains **9 questions**, 3 per skill.

### 3.3 Tutoring Logic

1. Load `algebra.owl` into an RDF graph.
2. Select the first skill that is not mastered and whose prerequisites are all mastered.
3. Pick an unused question for that skill (cycling if all have been used).
4. Check the answer by substituting it back into `a·x + b = c` using exact `Fraction` arithmetic, so there are no floating-point errors.
5. When all three skills are mastered, the session is complete.

---

## 4. Project Structure

```
algebracoach/
├── tutor.py           # Ontology builder, tutoring engine and web server
├── test_tutor.py      # Unit tests
├── algebra.owl        # Generated OWL / RDF-XML ontology
├── requirements.txt   # Python dependencies
└── test_results.txt   # Output of a passing test run
```

---

## 5. Getting Started

### 5.1 Prerequisites

- Python **3.8** or newer
- `rdflib` **7.x** (installed from `requirements.txt`)

### 5.2 Installation

```bash
# 1. Clone the repository
git clone <your-repository-url>
cd <repository-folder>

# 2. (Optional) create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

### 5.3 Run the App

```bash
python tutor.py
```

Then open **http://127.0.0.1:8765** in your browser.

> **Note:** If `algebra.owl` does not exist, it is generated automatically on first run.

---

## 6. Usage Guide

1. Read the equation shown on screen.
2. Type your value for `x` (for example `4`, `-2` or `3/2`).
3. Click **Check answer**, or **Get a hint** if you are stuck.
4. Answer two questions in a row correctly, without hints or mistakes, to master the skill and unlock the next one.
5. Click **Reset session** to start over.

---

## 7. Running the Tests

```bash
python test_tutor.py
```

or

```bash
python -m unittest -v test_tutor
```

The 10 tests cover:

- Ontology loading
- Correct and wrong answers
- Invalid input handling
- Hints and streak recovery
- Skill unlocking and course completion
- Negative coefficients
- Session reset

---

## 8. Extending the Project

**Add questions**

Append a tuple to `ITEMS` in `tutor.py`:

```python
(skill, coefficient, constant, rhs)
# e.g. ('Addition', 1, 5, 12)  ->  x + 5 = 12
```

Then delete `algebra.owl` and run `python tutor.py` to regenerate it.

**Add skills**

Add the skill name to `SKILLS` and a label in `build()`. Each skill automatically requires the one before it in the list.

---

## 9. Limitations

- Session state is held in memory and shared by everyone connected, so the app is designed for a **single local user**.
- The server binds to `127.0.0.1` and uses Python's built-in `http.server`, which is **not intended for production use**.

---

## 10. License

Add your preferred license here (for example, MIT).
