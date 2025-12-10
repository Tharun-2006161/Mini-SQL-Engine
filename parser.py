def parse_query(query):
    """
    Parses a SQL query string into a structured dictionary.
    Expected format: SELECT ... FROM ... [WHERE ...]
    """
    query = query.strip()
    
    # 1. Basic Validation
    if not query.lower().startswith("select"):
        return {"error": "Syntax Error: Query must start with SELECT"}
    
    parts = {}

    try:
        # 2. Split SELECT and FROM
        # We split by ' from ' (case insensitive simulation)
        # We first find the index of " from " to split correctly
        lower_query = query.lower()
        from_index = lower_query.find(" from ")
        
        if from_index == -1:
            return {"error": "Syntax Error: Missing FROM clause"}
        
        # Extract the SELECT part
        select_part = query[:from_index]
        # Remove "SELECT " word (first 7 chars)
        cols_string = select_part[7:].strip()
        
        # Handle Columns
        if cols_string == "*":
            parts['columns'] = '*'
        else:
            # Clean up spacing around commas
            parts['columns'] = [c.strip() for c in cols_string.split(',')]

        # 3. Handle WHERE part
        # The rest of the string starts after " FROM "
        rest_of_query = query[from_index + 6:].strip() # +6 is len(" from ")
        
        where_index = rest_of_query.lower().find(" where ")

        if where_index != -1:
            # We have a WHERE clause
            parts['table'] = rest_of_query[:where_index].strip()
            where_clause = rest_of_query[where_index + 7:].strip()
            
            # Parse Condition
            # Order matters: check >= before > so we don't split wrongly
            operators = ['>=', '<=', '!=', '=', '>', '<']
            condition = {}
            
            found_op = False
            for op in operators:
                if op in where_clause:
                    left, right = where_clause.split(op, 1)
                    condition['column'] = left.strip()
                    condition['operator'] = op
                    
                    # Handle value types
                    raw_val = right.strip()
                    # Check if string (quotes)
                    if (raw_val.startswith("'") and raw_val.endswith("'")) or \
                       (raw_val.startswith('"') and raw_val.endswith('"')):
                        condition['value'] = raw_val[1:-1]
                    # Check if number
                    else:
                        try:
                            if '.' in raw_val:
                                condition['value'] = float(raw_val)
                            else:
                                condition['value'] = int(raw_val)
                        except ValueError:
                             # Fallback to string if conversion fails
                            condition['value'] = raw_val
                    
                    found_op = True
                    break
            
            if not found_op:
                return {"error": "Syntax Error: Invalid operator in WHERE clause"}
                
            parts['where'] = condition
        else:
            # No WHERE clause
            parts['table'] = rest_of_query.strip()
            parts['where'] = None

        return parts

    except Exception as e:
        return {"error": f"Parsing Error: {str(e)}"}