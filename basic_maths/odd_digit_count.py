number = int(input("Enter a number: "))
digits = []
number = abs(number)
while number > 0:
    digit = number % 10
    number = number // 10
    if digit % 2 != 0:
        digits.append(digit)
    if number <= 0:
        break

print(f"Number of odd digits in the number is: {len(digits)}")
