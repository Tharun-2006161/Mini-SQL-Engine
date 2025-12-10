# Mini SQL Engine

## Overview
A lightweight, in-memory SQL query engine built in Python. This tool allows users to load CSV files and execute basic SQL queries via a Command Line Interface (CLI). It parses raw SQL strings and performs projection, filtering, and aggregation on the data.

## Features
- **Data Loading**: Loads CSV files dynamically.
- **Projection**: `SELECT *` or `SELECT col1, col2`.
- **Filtering**: `WHERE` clause with support for `=`, `!=`, `>`, `<`, `>=`, `<=`.
- **Aggregation**: `COUNT(*)` and `COUNT(column)`.
- **Error Handling**: Detects invalid syntax, missing files, or incorrect column names.

## Setup & Execution
### Prerequisites
- Python 3.x installed.

### How to Run
1. Clone this repository.
2. Navigate to the project folder.
3. Run the main script:
   ```bash
   python main.py