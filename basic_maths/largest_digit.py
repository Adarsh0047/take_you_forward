num = int(input("Enter a number: "))
digits = []
number = abs(num)
reverse = 0
largest = 0
while number > 0:
    digit = number % 10
    number = number // 10
    if digit > largest:
        largest = digit
    digits.append(digit)
    if number <= 0:
        break
print(f"Largest Digit: {largest}")
