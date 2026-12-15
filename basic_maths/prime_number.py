num = int(input("Enter a number: "))
digits = []
number = abs(num)
divisor_count = 0
for i in range(1, number):
    if number % i == 0:
        divisor_count += 1

if divisor_count == 1:
    print(f"This is a prime number")
else:
    print(f"This is not a prime number")
