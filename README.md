# Apache Log Status Extractor

### Preprocessing Tool for DFA (JFLAP) Experiments

This project provides a Python preprocessing script that extracts HTTP status codes
from Apache log files (Common Log Format - CLF) and separates them into three files:

- `status_200.txt` – all occurrences of HTTP status **200**
- `status_404.txt` – all occurrences of HTTP status **404**
- `status_other.txt` – all other valid HTTP status codes

The script is part of an academic project exploring the use of **Deterministic Finite Automata (DFA)**
to recognize patterns in server log data, specifically focusing on HTTP status codes.

---

## ✨ Features

- Extracts official HTTP status codes from CLF log lines
- Validates the token (must be exactly 3 digits and numeric)
- Separates results into three structured output files
- Handles malformed log entries safely
- Output is fully compatible with **JFLAP Multiple Run**
- Clean, modular, well-documented Python functions

---

## 📦 Requirements

- Python 3.10 or newer
- A `.txt` file containing Apache log lines in Common Log Format (CLF)

---

## ▶️ Usage

Run the script with:

```bash
python extract_status.py logs.txt
```

This will generate the following files in the same directory:

```bash
status_200.txt
status_404.txt
status_other.txt
```

Each file contains one status code per line, suitable for use with:

- JFLAP → Input → Multiple Run
- JFLAP → Load Inputs

## 🧠 Example

Input log line:

```bash
127.0.0.1 - - [10/Oct/2025:13:55:36 -0300] "GET /index.html HTTP/1.1" 200 2326
```

Extracted result:

```bash
200
```

Invalid example:

```bash
Client said "error=404"
```

→ Output: ignored (returns None)

## 🧩 Integration with JFLAP

1. Open your DFA file (e.g., AFD_200.jff).
2. Go to: Input → Multiple Run
3. Click Load Inputs and choose a file such as: status_200.txt, status_404.txt, status_other.txt
4. Click Run Inputs to evaluate each string.

This workflow is ideal for evaluating recognition patterns in DFAs.
