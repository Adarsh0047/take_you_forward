num = int(input("Enter a number: "))
digits = []
number = abs(num)
prime_count = 0
for i in range(1, number):
    divisor_count = 0
    for j in range(1, i):
        if i % j == 0:
            divisor_count += 1
    if divisor_count == 1:
        prime_count += 1

print(f"Number of prime numbers until {number}: {prime_count}")
