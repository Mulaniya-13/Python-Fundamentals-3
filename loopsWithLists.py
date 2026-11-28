nums = [1,2,3,10,4] # list of numbers

y=10
idx=0

for val in nums:
    if val==y:
        print(f"Found {y} at index {idx}")
        break
    idx+=1