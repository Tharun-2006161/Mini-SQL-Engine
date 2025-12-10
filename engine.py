import csv
import os

def load_data(filename):
    """Loads CSV data into a list of dictionaries."""
    if not os.path.exists(filename):
        return None, f"Error: File '{filename}' not found."
    
    try:
        data = []
        with open(filename, mode='r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Basic cleaning: strip spaces from keys and values
                clean_row = {k.strip(): v.strip() for k, v in row.items() if k}
                data.append(clean_row)
        return data, None
    except Exception as e:
        return None, f"Error reading file: {e}"

def execute_query(parsed_query):
    """Executes the parsed query logic."""
    if "error" in parsed_query:
        return parsed_query["error"]

    # 1. Load Data
    table_name = parsed_query.get('table')
    data, err = load_data(table_name)
    if err:
        return err

    filtered_data = []

    # 2. Filtering (WHERE)
    if parsed_query['where']:
        target_col = parsed_query['where']['column']
        op = parsed_query['where']['operator']
        target_val = parsed_query['where']['value']

        for row in data:
            if target_col not in row:
                return f"Error: Column '{target_col}' not found in table."

            row_val = row[target_col]

            # Type Conversion for Comparison
            # If target_val is number, try to convert row_val to number
            if isinstance(target_val, (int, float)):
                try:
                    row_val = float(row_val)
                except ValueError:
                    pass # Keep as string if it fails

            # Comparison Logic
            match = False
            if op == '=': match = row_val == target_val
            elif op == '!=': match = row_val != target_val
            elif op == '>': match = row_val > target_val
            elif op == '<': match = row_val < target_val
            elif op == '>=': match = row_val >= target_val
            elif op == '<=': match = row_val <= target_val

            if match:
                filtered_data.append(row)
    else:
        filtered_data = data

    # 3. Aggregation (COUNT)
    cols = parsed_query['columns']
    # Check if we are dealing with a COUNT function
    if isinstance(cols, list) and len(cols) == 1:
        col_name = cols[0].upper()
        if col_name.startswith("COUNT(") and col_name.endswith(")"):
            inner_col = col_name[6:-1].strip() # Remove COUNT( and )
            
            if inner_col == "*":
                return f"Count: {len(filtered_data)}"
            else:
                # Count non-empty values
                count = 0
                for row in filtered_data:
                    if row.get(inner_col, "") != "":
                        count += 1
                return f"Count: {count}"

    # 4. Projection (SELECT)
    if cols == '*':
        return filtered_data
    else:
        final_result = []
        for row in filtered_data:
            new_row = {}
            for c in cols:
                if c not in row:
                    return f"Error: Column '{c}' not found."
                new_row[c] = row[c]
            final_result.append(new_row)
        return final_result 