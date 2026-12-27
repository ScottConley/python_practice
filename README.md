# Python Practice (`python_practice`)

A collection of focused Python exercises built from scratch to demystify "Pythonic" syntax and build strong fundamentals ahead of the Data Science portion of the **9S100 ADA** course.

## Philosophy

Concise Python idioms (like `.get()`, comprehensions, `zip()`, and `any()`) often look like unreadable "black magic" to beginners, even when the underlying logic is straightforward. 

Each exercise in this repository follows a two-step approach:
1. **Explicit Logic First:** Solve the problem using basic loops, conditionals, and standard control flow to see every step clearly.
2. **Pythonic Refactor:** Translate that exact same logic into concise, idiomatic Python side-by-side so classmates can compare both approaches directly.

## Repository Structure

### Completed
* **`tuples_dictionaries/`** — Tuple unpacking, dictionary lookups, and comparing explicit `if/else` key initialization against `dict.get(key, default)`.
* **`comprehensions_and_sets/`** — Set comprehensions, set algebra (differences `-`), dictionary comprehensions, unused variable unpacking (`_`), first-class functions, and generator expressions with `any()`.

### Roadmap
* **`03_zip_and_stdlib/`** — Parallel iteration with `zip()`, building dictionaries from paired sequences (`dict(zip(...))`), and standard library utilities (`statistics`, `pathlib`, `itertools`).
* **`04_classes_fundamentals/`** — Demystifying `class`, `__init__`, `self`, instance state, and methods by building stateful data transformers from scratch (the foundation behind Scikit-Learn/PyTorch APIs).
* **`05_classes_dunder_dataclasses/`** — Special methods (`__repr__`, `__len__`, `__getitem__`) and `@dataclass` for clean, structured data modeling.
* **`06_mini_pipeline/`** — End-to-end capstone combining parallel iteration, standard library helpers, and custom classes into a cohesive data-processing workflow.

## Running the Scripts

Each directory contains standalone Python scripts using only the Python standard library.

```bash
# Clone the repository
git clone https://github.com
cd python_practice

# Run an exercise
python3 comprehensions_and_sets/<filename>.py
```

