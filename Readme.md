

# Resume Parsing Framework (Python)

This project implements a **pluggable, object-oriented resume parsing framework** in Python.  
The goal is not perfect resume parsing accuracy, but to demonstrate **clean Object-Oriented Design (OOD)**, clear separation of concerns, extensibility, and testability.

The framework extracts structured data from resumes in different file formats and outputs a consistent JSON-like object containing:

- Name
- Email
- Skills



## Why this project exists

In real systems, resume parsing evolves constantly:
- New file formats are introduced
- Extraction strategies improve over time
- ML or LLM models replace rule-based logic

This project is designed as a **framework**, not a script.  
You can add new parsers or new extraction strategies **without changing existing code**, following the Open/Closed Principle.

---

## High-level architecture

The system is intentionally split into independent layers:

### 1. File Parsers
Responsible only for reading files and returning raw text.

- `PDFParser` → parses `.pdf` files
- `WordParser` → parses `.docx` files

All file parsers implement a common `FileParser` abstraction.

---

### 2. Field Extractors
Each field is extracted using its own strategy.

- `NameExtractor` → simple rule-based strategy
- `EmailExtractor` → regex-based strategy
- `SkillsExtractor` → **ML-based strategy using spaCy (NER)**

All extractors implement a shared `FieldExtractor` abstraction, making them easily replaceable.

---

### 3. ResumeExtractor (Coordinator)
Orchestrates all field extractors and assembles the final structured result.

---

### 4. ResumeParserFramework (Entry Point)
This is the only class the user interacts with.  
It:
- Detects file type (`.pdf` or `.docx`)
- Selects the appropriate parser
- Runs the extraction pipeline
- Returns a `ResumeData` object

---

## Output format

Each parsed resume produces a structured object:

```json
{
  "name": "John Doe",
  "email": "john.doe@gmail.com",
  "skills": ["Python", "Machine Learning", "LLM"]
}
````

Internally, this is represented using a strongly typed `ResumeData` dataclass.

---

## Project structure

```
resume-parser/
├── main.py
├── requirements.txt
├── README.md
│
├── resume_parser/
│   ├── parsers/
│   ├── extractors/
│   ├── models/
│   └── framework/
│
├── tests/
└── examples/
```

This structure follows Python best practices and clean separation of responsibilities.

---

## Installation & setup

### 1. Create and activate virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Mac / Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Download spaCy language model

```bash
python -m spacy download en_core_web_sm
```

This model is used to demonstrate an ML-based extraction strategy for skills.

spaCy documentation:
[https://spacy.io/usage/models](https://spacy.io/usage/models)

---

## Running the application

Make sure you have sample resume files inside the `examples/` directory:

```
examples/
├── sample_resume.docx
└── sample_resume.pdf
```

Then run:

```bash
python main.py
```

You should see output similar to:

```text
ResumeData(name='John Doe', email='john.doe@gmail.com', skills=['Python', 'Machine Learning'])
```

---

## Running tests

```bash
pytest
```

The tests validate:

* Framework initialization
* Parser wiring
* Extractor integration

---

## Design decisions (important)

* **OOD over accuracy**
  The assignment explicitly prioritizes design over parsing precision.

* **Pluggable architecture**
  New parsers or extractors can be added without modifying existing classes.

* **ML usage where it makes sense**
  Only skills extraction uses ML (NER). Simpler fields use simpler strategies.

* **Single responsibility everywhere**
  Parsers parse. Extractors extract. Coordinators coordinate.

---

## How to extend this framework

* Add a new file format:

  * Create a new class implementing `FileParser`
* Add a new field:

  * Create a new `FieldExtractor`
  * Register it in `ResumeExtractor`
* Replace ML strategy:

  * Swap spaCy with an LLM or embedding-based approach

No core logic needs to be rewritten.

---

## Notes

* API keys are intentionally not included.
* Parsing accuracy may vary and is not the focus.
* This project is designed for clarity, extensibility, and maintainability.

---

## Author

Created as part of a technical assignment to demonstrate Python OOD, framework design, and clean architecture.

````

---

