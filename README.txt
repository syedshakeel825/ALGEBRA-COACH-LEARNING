# AlgebraCoach

An ontology-guided tutoring system for practising linear equations. Skills and questions are modelled in an OWL ontology (built and queried with [rdflib](https://rdflib.readthedocs.io/)), and the tutor uses that knowledge graph to decide which topic a student should work on next. It runs as a small web app using only Python's standard library for the server.

## Features

- **Ontology-driven curriculum**: skills, prerequisites and questions live in `algebra.owl`, not in hard-coded logic.
- **Prerequisite checking**: a skill is only unlocked once everything it `requires` has been mastered.
- **Mastery tracking**: two consecutive correct answers, with no hints and no earlier mistakes on that question, master a skill.
- **Hints and feedback**: students can request a hint and receive a worked explanation after each correct answer.
- **Flexible input**: answers can be integers, fractions (`3/2`) or decimals (`1.5`); invalid input does not count as an attempt.
- **Progress panel**: shows each skill as *Locked*, *In progress* or *Mastered*, plus attempt and correct-answer counts.
- **Reset**: restart the session at any time.

## How it works

### The ontology

The ontology uses the namespace `https://example.org/algebracoach#` and defines:

| Element | Type | Purpose |
|---|---|---|
| `Skill` | Class | A topic the student can master |
| `Question` | Class | A practice equation |
| `assesses` | Object property | Question → Skill it tests |
| `requires` | Object property | Skill → prerequisite Skill |
| `coefficient`, `constant`, `rhs` | Datatype properties | The equation `coefficient·x + constant = rhs` |
| `prompt`, `hint`, `explanation` | Datatype properties | Text shown to the student |

### Skills and curriculum

The three skills form a prerequisite chain:

```
Additive equations  →  Multiplicative equations  →  Two-step equations
   x + b = c               ax = c                      ax + b = c
```

There are 9 questions in total, 3 per skill.

### Tutoring logic

1. The tutor loads `algebra.owl` into an RDF graph.
2. It selects the first skill that is not yet mastered and whose prerequisites are all mastered.
3. It picks an unused question for that skill (cycling through them if all have been used).
4. Answers are checked by substituting them back into the equation (`a·x + b = c`) using exact `Fraction` arithmetic, so there are no floating-point errors.
5. When all skills are mastered, the session is complete.

## Project structure

```
.
├── tutor.py           # Ontology builder, tutoring engine and web server
├── test_tutor.py      # Unit tests
├── algebra.owl        # Generated OWL/RDF-XML ontology
├── requirements.txt   # Python dependencies
└── test_results.txt   # Output of a passing test run
```

## Getting started

### Requirements

- Python 3.8 or newer
- `rdflib` 7.x (installed from `requirements.txt`)

### Installation

```bash
git clone <your-repository-url>
cd <repository-folder>

# optional but recommended
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

### Run the app

```bash
python tutor.py
```

Then open **http://127.0.0.1:8765** in your browser.

If `algebra.owl` does not exist, it is generated automatically on first run. To regenerate it manually, delete the file and run `python tutor.py` again.

### Run the tests

```bash
python test_tutor.py
```

or

```bash
python -m unittest -v test_tutor
```

The tests cover ontology loading, correct and wrong answers, invalid input, hints, streak recovery, skill unlocking, negative coefficients, completion and reset.

## Usage

1. Read the equation and type your value for `x` (for example `4`, `-2` or `3/2`).
2. Click **Check answer**, or **Get a hint** if you are stuck.
3. Answer two questions in a row correctly, without hints or mistakes, to master the skill and unlock the next one.
4. Use **Reset session** to start over.

## Extending the project

- **Add questions**: append tuples to `ITEMS` in `tutor.py` in the form `(skill, coefficient, constant, rhs)`, then delete `algebra.owl` and rerun to regenerate it.
- **Add skills**: add the name to `SKILLS` and a label in `build()`. Each skill automatically requires the one before it in the list.

## Limitations

- Session state is held in memory and shared by everyone connected to the server, so it is designed for a single local user.
- The server binds to `127.0.0.1` only and uses Python's built-in `http.server`, which is not intended for production use.

## License

Add your preferred license here (for example MIT).
