with open("input.txt") as f:
    program = f.read().strip()

colors = "roygbv"

counts = {}
for letter in program:
    if letter in counts:
        counts[letter] += 1
    else:
        counts[letter] = 1

current = 0
total = 0

for step in range(len(program)):
    for distance in range(6, 0, -1):
        target = (current + distance) % 6
        letter = colors[target]

        if counts.get(letter, 0) > 0:   
            counts[letter] -= 1         
            total += distance
            current = target
            break                       

print(total)