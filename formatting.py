# a=3
# b=5
# sum = a+b

# # using format() => simple formatting
# print("The sum of {} and {} is {}".format(a,b,sum))
# print("language is {}".format("Python"))

# # index based formatting
# print("The sum of {1} and {0} is {2}".format(a,b,sum))
    
# value based formatting
# print("The sum of {a} and {b} is {sum}".format(a=10 , b=20, sum = 30))

# F-strings => formatted string literals (Literal String Interpolation)
a=3
b=5

print(f"The sum of {a} and {b} is {a+b}")
print(f"Average of {a} and {b} is {(a+b)/2}")