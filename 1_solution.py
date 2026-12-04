import copy

filename = "1_input.txt"
with open(filename) as file:
    IDs_all = [int(line.rstrip()) for line in file]

IDs = set(IDs_all)
# print(IDs)

print(f"{len(IDs)} IDs in {len(IDs_all)} entries")

counts = {id: 0 for id in IDs}
for id in IDs_all:
    counts[id] += 1

first = (None, 0)
second = (None, 0)
third = (None, 0)
for id, count in counts.items():
    if count > first[1]:
        third = copy.deepcopy(second)
        second = copy.deepcopy(first)
        first = (id, count)
    elif count > second[1]:
        third = copy.deepcopy(second)
        second = (id, count)
    elif count > third[1]:
        third = (id, count)
print(f"First: {first}")
print(f"Second: {second}")
print(f"Third: {third}")


product = first[0] * second[0] * third[0]
print(f"Product: {product}")
