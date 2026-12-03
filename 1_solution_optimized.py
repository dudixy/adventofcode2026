from collections import Counter

filename = "1_input.txt"
with open(filename) as file:
    counts = Counter(int(line) for line in file)

counts_sorted = sorted(counts.items(), key=lambda x: x[1], reverse=True)

product = counts_sorted[0][0] * counts_sorted[1][0] * counts_sorted[2][0]
print(f"Product: {product}")
