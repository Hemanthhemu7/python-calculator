# Python Calculator

[![CI](https://github.com/Hemanthhemu7/python-calculator/actions/workflows/ci.yml/badge.svg)](https://github.com/Hemanthhemu7/python-calculator/actions/workflows/ci.yml)

A clean, interactive command-line calculator built with Python 3. It supports core arithmetic operations with input validation, finite-number checks, and division-by-zero protection.

## Features

- Addition (`+`), Subtraction (`-`), Multiplication (`*`), and Division (`/`)
- Modulo (`%`) and Power (`^`) operations
- Clean number formatting (e.g., `10 + 5 = 15` instead of `15.0`)
- Safe numeric validation (rejects non-numeric text, `inf`, and `nan`)
- Division-by-zero, modulo-by-zero, and overflow protection
- Continuous calculation loop until you choose Exit

## Requirements

- Python 3.8 or newer (uses only the Python standard library — no external packages needed)

## Project Structure

```text
python-calculator/
├── .github/workflows/ci.yml
├── tests/test_calculator.py
├── calculator.py
├── LICENSE
└── README.md
```

## Run Locally

```bash
git clone https://github.com/Hemanthhemu7/python-calculator.git
cd python-calculator
python calculator.py
```

## Run Tests

```bash
pip install pytest
python -m pytest -v
```

## Author

**Hemanth M** — Final-year BCA Student, University of Mysore

- GitHub: [github.com/Hemanthhemu7](https://github.com/Hemanthhemu7)
- Portfolio: [hemanthhemu7.github.io](https://hemanthhemu7.github.io)

## License

This project is licensed under the [MIT License](LICENSE).
