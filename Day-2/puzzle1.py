with open("input.txt") as f:
    program = f.read().strip()
    
colors = "roygbv" 

current = 0
total = 0

for letter in program:
    target = colors.index(letter)
    
    distance = (target - current) % 6
    if distance == 0:
        distance = 6
    total += distance
    current = target
    
print(total)
    