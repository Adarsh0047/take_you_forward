num = int(input("Enter a number: "))
digits = []
number = abs(num)
reverse = 0
while number > 0:
    digit = number % 10
    number = number // 10
    reverse = reverse * 10 + digit
    digits.append(digit)
    if number <= 0:
        break

if reverse == abs(num):
    print(f"Palindrome")
else:
    print(f"Not a Palindrome")
