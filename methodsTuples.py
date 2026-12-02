tuple=(1,2,3,4,5)

sum =0
for val in tuple:
    sum += val

print("The sum of all elements in the tuple is:", sum)    

print(tuple.index(3)) # returns the index of the first occurrence of the specified value
print(tuple.count(2)) # returns the number of times the specified value appears in the tuple