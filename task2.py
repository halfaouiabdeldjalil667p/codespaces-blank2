direction = input("Convert from (C) Celsius or (F) Fahrenheit? ").strip().upper()

if direction == "C":
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = celsius * 1.8 + 32
    print("Result:", fahrenheit, "°F")
elif direction == "F":
    fahrenheit = float(input("Enter temperature in Fahrenheit: "))
    celsius = (fahrenheit - 32) / 1.8
    print("Result:", celsius, "°C")
else:
    print("Invalid choice. Please enter C or F.")