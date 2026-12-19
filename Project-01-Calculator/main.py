"""Interactive calculator and common unit/currency converter."""
def calculator():
    print("\nCalculator: +, -, *, /")
    try:
        a = float(input("First number: "))
        op = input("Operator (+ - * /): ").strip()
        b = float(input("Second number: "))
        if op == "+": result = a + b
        elif op == "-": result = a - b
        elif op == "*": result = a * b
        elif op == "/" and b != 0: result = a / b
        elif op == "/": raise ZeroDivisionError
        else:
            print("Unsupported operator."); return
        print(f"Result: {result:g}")
    except ValueError:
        print("Please enter valid numbers.")
    except ZeroDivisionError:
        print("Cannot divide by zero.")

def convert_units():
    print("\nUnit conversion")
    print("1. km to miles  2. miles to km  3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius  5. kg to pounds  6. pounds to kg")
    choice = input("Choose: ").strip()
    try:
        value = float(input("Value: "))
        conversions = {
            "1": (value * 0.621371, "miles"),
            "2": (value / 0.621371, "km"),
            "3": (value * 9 / 5 + 32, "°F"),
            "4": ((value - 32) * 5 / 9, "°C"),
            "5": (value * 2.20462, "lb"),
            "6": (value / 2.20462, "kg"),
        }
        if choice not in conversions:
            print("Invalid conversion."); return
        result, unit = conversions[choice]
        print(f"Converted: {result:.2f} {unit}")
    except ValueError:
        print("Please enter a valid number.")

def currency_converter():
    # Illustrative fixed rates; update them before relying on them.
    rates = {"USD": 1.0, "INR": 83.0, "EUR": 0.92, "GBP": 0.79}
    print("Supported currencies:", ", ".join(rates))
    source = input("From currency: ").strip().upper()
    target = input("To currency: ").strip().upper()
    try:
        amount = float(input("Amount: "))
        if source not in rates or target not in rates:
            print("Unsupported currency."); return
        converted = amount / rates[source] * rates[target]
        print(f"{amount:.2f} {source} = {converted:.2f} {target}")
        print("Note: sample rates only, not live exchange rates.")
    except ValueError:
        print("Please enter a valid amount.")

def main():
    while True:
        print("\n=== Interactive Calculator & Unit Converter ===")
        print("1. Calculator  2. Unit conversion  3. Currency conversion  0. Exit")
        choice = input("Select: ").strip()
        if choice == "1": calculator()
        elif choice == "2": convert_units()
        elif choice == "3": currency_converter()
        elif choice == "0": print("Goodbye!"); break
        else: print("Choose 0, 1, 2, or 3.")
if __name__ == "__main__":
    main()
