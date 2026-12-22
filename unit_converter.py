import math
def km_to_miles(km):
    return km * 0.621371
def miles_to_km(miles):
    return miles * 1.60934
def meters_to_feet(meters):
    return meters * 3.28084

def kg_to_pounds(kg):
    return kg * 2.20462
def pounds_to_kg(pounds):
    return pounds * 0.453592

def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

def get_number():
    while True:
        value = input("Enter the value to convert: ").strip()

        if value == "":
            print("Error: Input cannot be empty.")
            continue

        try:
            number = float(value)

            if not math.isfinite(number):
                print("Error: Enter a valid finite number.")
                continue
            return number
        except ValueError:
            print("Error: Please enter numbers only.")
def main():

    while True:
        print("\n===== UNIT CONVERTER =====")
        print("1. Length Conversion")
        print("2. Weight Conversion")
        print("3. Temperature Conversion")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "4":
            print("Thank you for using Unit Converter!")
            break

        if choice not in ["1", "2", "3"]:
            print("Invalid choice! Please select 1 to 4.")
            continue

        if choice == "1":
            print("\n--- LENGTH CONVERSION ---")
            print("1. Kilometers to Miles")
            print("2. Miles to Kilometers")
            print("3. Meters to Feet")

            option = input("Choose conversion (1-3): ").strip()

            if option not in ["1", "2", "3"]:
                print("Invalid conversion option!")
                continue

            number = get_number()

            if option == "1":
                result = km_to_miles(number)
                print(f"Result: {result:.2f} miles")

            elif option == "2":
                result = miles_to_km(number)
                print(f"Result: {result:.2f} kilometers")

            else:
                result = meters_to_feet(number)
                print(f"Result: {result:.2f} feet")

        elif choice == "2":
            print("\n--- WEIGHT CONVERSION ---")
            print("1. Kilograms to Pounds")
            print("2. Pounds to Kilograms")

            option = input("Choose conversion (1-2): ").strip()

            if option not in ["1", "2"]:
                print("Invalid conversion option!")
                continue

            number = get_number()

            if option == "1":
                result = kg_to_pounds(number)
                print(f"Result: {result:.2f} pounds")

            else:
                result = pounds_to_kg(number)
                print(f"Result: {result:.2f} kg")

        elif choice == "3":
            print("\n--- TEMPERATURE CONVERSION ---")
            print("1. Celsius to Fahrenheit")
            print("2. Fahrenheit to Celsius")

            option = input("Choose conversion (1-2): ").strip()

            if option not in ["1", "2"]:
                print("Invalid conversion option!")
                continue

            number = get_number()

            if option == "1":
                result = celsius_to_fahrenheit(number)
                print(f"Result: {result:.2f} Fahrenheit")

            else:
                result = fahrenheit_to_celsius(number)
                print(f"Result: {result:.2f} Celsius")

if __name__ == "__main__":
    main()
