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


with open("input.txt", "r") as file:
    s = ''.join(line.strip() for line in file)

print(func(s))