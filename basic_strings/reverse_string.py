inp = input("Enter a string: ")
reverse = ""
for i in range(len(inp) - 1, -1, -1):
    reverse += inp[i]

print(f"Reversed String: {reverse}")
