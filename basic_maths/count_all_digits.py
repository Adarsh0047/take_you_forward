number = int(input("Enter a number: "))
digits = []
number = abs(number)
while number > 0:
    digit = number % 10
    number = number // 10
    digits.append(digit)
    if number <= 0:
        break

print(f"Number of digits in the number is: {len(digits)}")
