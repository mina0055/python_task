n, m = map(int, input().split())
matrix = [input() for _ in range(n)]
decoded = ""
for col in range(m):
    for row in range(n):
        decoded += matrix[row][col]
output = ""
for i in range(len(decoded)):
    char = decoded[i]

    if char.isalnum():
        output += char
    else:
        if i > 0 and i < len(decoded) - 1:
            prev_char = decoded[i - 1]
            next_char = decoded[i + 1]
            if prev_char.isalnum() and next_char.isalnum():
                output += ' '
            else:
                output += char
        else:
            output += char
print(output)
