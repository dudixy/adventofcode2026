filename = "1_input.txt"
counts = {}
with open(filename) as file:
    for line in file:
        id = int(line)
        counts[id] = counts.get(id, 0) + 1
counts_sorted = sorted(counts.items(), key=lambda x: x[1], reverse=False)

product = counts_sorted[0][0] * counts_sorted[1][0] * counts_sorted[2][0]
print(f"Product: {product}")
