n = int(input("Enter the number of grades: "))

total = 0
for i in range(n):
    grade = float(input(f"Enter grade {i + 1} (1-6): "))
    total += grade

average = total / n
print(f"Average: {average:.2f}")

if average >= 3.0:
    print("The student passed.")
else:
    print("The student did not pass.")