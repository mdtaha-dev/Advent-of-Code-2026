
with open("input.txt") as f:
    lines = f.read().splitlines()
    
hash_map = {}

for line in lines:
    num = int(line)
    
    if num in hash_map:
        hash_map[num] +=1
    else:
        hash_map[num] = 1
        
        
def sortedFunc(hash_map):
    sortedDict = {}
    
    while hash_map:
        min_key = min(hash_map, key=hash_map.get)
        sortedDict[min_key] = hash_map.pop(min_key)
        revSortedDict = list(sortedDict)[-3:]
    return revSortedDict

top_three = sortedFunc(hash_map)

final_ans = 1
for num in top_three:
    final_ans *= num
    
print(final_ans)