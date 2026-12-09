num = int(input("Enter a number: "))
digits = []
number = abs(num)
while number > 0:
    digit = number % 10
    number = number // 10
    digits.append(digit)
    if number <= 0:
        break

print(f"Number of digits in the number is: {len(digits)}")

armstrong = 0
for digit in digits:
    print(f"Digit power: {digit ^ len(digits)}, digit is {digit}")
    armstrong += digit ^ len(digits)

if num == armstrong:
    print(f"This is an armstrong number")
else:
    print(f"This is not an armstrong number")