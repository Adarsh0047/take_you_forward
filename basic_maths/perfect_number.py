num = int(input("Enter a number: "))
digits = []
number = abs(num)
perfect_no_sum = 0
for i in range(1, number):
    if number % i == 0:
        perfect_no_sum += i

if perfect_no_sum == number:
    print(f"This is a perfect number")
else:
    print(f"This is not a perfect number")
