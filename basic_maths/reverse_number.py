number = int(input("Enter a number: "))
digits = []
number = abs(number)
reverse = 0
while number > 0:
    digit = number % 10
    number = number // 10
    reverse = reverse * 10 + digit
    digits.append(digit)
    if number <= 0:
        break

print(f"Reversed Number: {reverse}")
