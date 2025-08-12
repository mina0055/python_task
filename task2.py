# Function to generate all combinations (like itertools.product)
def generate_combinations(lists, index=0, current=[], all_combinations=[]):
    if index == len(lists):
        all_combinations.append(current[:])
        return
    for num in lists[index]:
        current.append(num)
        generate_combinations(lists, index + 1, current, all_combinations)
        current.pop()

# Read inputs
K, M = map(int, input().split())
lists = []

for _ in range(K):
    data = list(map(int, input().split()))
    lists.append(data[1:])  # Skip first number (length)

# Generate all combinations
all_combinations = []
generate_combinations(lists, 0, [], all_combinations)

# Find the max S
max_s = 0
for combo in all_combinations:
    s = sum(x * x for x in combo) % M
    if s > max_s:
        max_s = s

# Output the result
print(max_s)
