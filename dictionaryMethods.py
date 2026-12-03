info ={
    "name": "Aashish",
    "cgpa": 8.0,
    "subjects": ["Maths","Science"],
    3.14: "PI"
}

print(info.keys()) # returns all the keys in the dictionary
print(info.values()) # returns all the values in the dictionary
print(info.items()) # returns all the key-value pairs in the dictionary as tuples
print(info.get("name")) # returns the value associated with the key "name"
print(info.update({"city": "New York"})) # adds a new key-value pair to the dictionary
print(info) # prints the updated dictionary