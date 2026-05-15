# TaskWhiz Backend

AI-powered backend for converting messy natural-language task input into structured task data for the TaskWhiz Android app.

---

# Features

- Natural language task parsing
- AI-powered task title cleanup using Llama 3.2 1B
- Reminder extraction
- Due-date extraction
- Priority detection
- Task item extraction
- Tag/category detection
- Timestamp conversion
- FastAPI backend
- Local GGUF inference using llama.cpp

---

# Example

## Input

```text
I have to plan the project tomorrow, set reminder at 2pm
```

## Output

```json
{
  "title": "Plan project",
  "dueAt": null,
  "reminderAt": 1778846400000,
  "priorityLevel": 2,
  "taskItems": [],
  "tag": "work",
  "rawInput": "I have to plan the project tomorrow, set reminder at 2pm"
}
```

---

# Project Structure

```text
taskwhiz_backend/
│
├── model/
│   └── Llama-3.2-1B-Instruct-Q4_K_M.gguf
│
├── task_processing/
│   ├── preprocess/
│   ├── ai/
│   ├── postprocess/
│   └── task_pipeline.py
│
├── api/
│   ├── request_models.py
│   ├── response_models.py
│   └── routes.py
│
├── main.py
├── requirements.txt
├── README.md
└── .env
```

---

# Recommended Python Version

```text
Python 3.11
```

Python 3.13 may cause compatibility/build issues with:
- llama-cpp-python
- numpy
- native dependencies

---

# Setup

## 1. Create Virtual Environment

### Windows

```powershell
py -3.11 -m venv .venv
```

Activate:

```powershell
.\.venv\Scripts\activate
```

---

## 2. Install Dependencies

```bash
pip install --upgrade pip setuptools wheel

pip install -r requirements.txt
```

---

# Model Setup

Download:

```text
Llama-3.2-1B-Instruct-Q4_K_M.gguf
```

Place inside:

```text
model/
```

---

# Run Tests

## AI Test

```bash
python -m task_processing.ai.test_ai
```

## Postprocess Test

```bash
python -m task_processing.postprocess.test_postprocess
```

---

# Backend Flow

```text
Raw User Input
        ↓
Preprocessing
        ↓
AI Title Cleanup
        ↓
Postprocessing
        ↓
Final Structured Task JSON
```

---

# Technologies Used

- Python
- FastAPI
- llama.cpp
- llama-cpp-python
- Llama 3.2 1B Instruct
- dateparser
- pytz

---

# Future Improvements

- Multi-language support
- Better NLP preprocessing
- Smarter task item extraction
- AWS deployment
- Streaming inference
- User-specific reminders
- Context-aware parsing

---

# Author

Cherishma Shankar