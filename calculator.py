import math

# Safe set of functions and constants allowed in expressions
# This restricts eval() to only use these predefined functions for security
ALLOWED = {
    "abs": abs, "round": round, "pow": pow,
    "sqrt": math.sqrt, "sin": math.sin, "cos": math.cos, "tan": math.tan,
    "pi": math.pi, "e": math.e
}

def main():
    """Main calculator function with history tracking and result memory."""
    print("=== Welcome to calculator ===")
    print("=== You can use the 'abs', 'round', 'pow', 'sqrt', 'sin', 'cos', 'tan', 'pi', and 'e' ===")
    print("=== You can exit the app by writing 'back', 'exit', or 'end' ===")
    print("=== Use 'c' to clear the result ===")
    print("=== Enter 'history' to get the last 5 results")

    history = []  # Stores last 5 calculation results
    last_result = 0  # Stores the result of the last calculation
    first_time = True  # Tracks if this is the first calculation
    while True:
        expression = input("Enter your operation: ").strip().lower()

        if expression in ("exit", "back", "end"):
            print("Thanks for using our calculator😊")
            return

        elif expression in ("c", 'clear'):
            last_result = 0
            first_time = True
            print("Memory cleared.")
            continue

        elif expression == "":
            continue

        elif expression == "history":
            if not history:
                print("No history yet.")
            else:
                print("Last results:")
                for i, expr, res in history:
                    # Format result same way as in main output
                    if isinstance(res, float) and not res.is_integer():
                        formatted_res = f"{res:.2f}"
                    else:
                        formatted_res = str(int(res))
                    print(f"{i}: ({expr} = {formatted_res})")
            continue


        # Replace "result" keyword with the last result value
        expression = expression.replace("result", str(last_result))

        # If input starts with an operator, prepend last result for chained calculations
        # Example: if last result was 5, typing "+3" becomes "5+3"
        if not first_time and expression[0] in "+-*/":
            expression = f"{last_result}{expression.lstrip()}"

        try:
            # Evaluate expression safely by restricting builtins and allowing only predefined functions
            result = eval(expression, {"__builtins__": None}, ALLOWED)

            if isinstance(result, float) and not result.is_integer():
                print(f"Answer: {result:.2f}")
            else:
                print(f"Answer: {int(result)}")

            last_result = result
            # Add to history and maintain only last 5 entries
            history.append((len(history)+1, expression, result))
            if len(history) > 5:
                history.pop(0)  # Remove oldest entry if history exceeds 5 items

            first_time = False

        except ZeroDivisionError:
            print("Error: division by zero.")

        except Exception as e:
            print(f"Invalid expression ({e}). Try again.")

if __name__ == "__main__":
    main()