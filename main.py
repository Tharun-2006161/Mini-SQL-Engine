import parser
import engine
import sys

def print_result(result):
    if isinstance(result, list):
        if not result:
            print("No results found.")
            return
        
        # Get headers
        headers = list(result[0].keys())
        
        # Simple formatting
        print("\n" + " | ".join(headers))
        print("-" * (len(headers) * 10))
        
        for row in result:
            values = [str(row[h]) for h in headers]
            print(" | ".join(values))
        print(f"\n({len(result)} rows returned)")
        
    else:
        # It's a string (Error message or Count result)
        print(f"\n{result}")

def main():
    print("========================================")
    print("   Mini SQL Engine (CLI Version)   ")
    print("========================================")
    print("Supported Commands:")
    print(" - SELECT * FROM file.csv")
    print(" - SELECT name, age FROM file.csv WHERE age > 20")
    print(" - SELECT COUNT(*) FROM file.csv")
    print(" - Type 'exit' or 'quit' to close.")
    print("========================================")

    while True:
        try:
            user_input = input("\nSQL> ")
            
            if user_input.strip().lower() in ['exit', 'quit']:
                print("Exiting...")
                break
            
            if not user_input.strip():
                continue

            # Step 1: Parse
            parsed = parser.parse_query(user_input)
            
            # Step 2: Execute
            result = engine.execute_query(parsed)
            
            # Step 3: Display
            print_result(result)

        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"System Error: {e}")

if __name__ == "__main__":
    main()