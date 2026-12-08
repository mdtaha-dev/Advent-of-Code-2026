def func(s):
    n = len(s)

    for k in range(1, n + 1):
        slots = {}

        valid = True

        for i in range(n):
            if s[i] == '?':
                continue

            pos = i % k

            if pos in slots and slots[pos] != s[i]:
                valid = False
                break

            slots[pos] = s[i]

        if valid:
            return k


total = 0

with open("input.txt", "r") as file:
    for line in file:
        s = line.strip()

        if s:
            total += func(s)

print(total)