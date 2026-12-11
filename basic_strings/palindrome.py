inp = input("Enter a string: ").lower()
reverse = ""
for i in range(len(inp) - 1, -1, -1):
    reverse += inp[i]

if reverse == inp:
    print("It is a palindrome")
else:
    print("It is not a palindrome")
