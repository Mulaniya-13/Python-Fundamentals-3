info = {
    "name": "Aashish",
    "cgpa": 7.5,
    "subjects": ["Python", "Java", "C++"],
    3.14 : "PI"
}

print(info)
print(type(info)) # <class 'dict'>
print(info["name"]) # Aashish
print(info[3.14]) # PI
info["cgpa"] = 8.0 # updating the value of cgpa
print(info["cgpa"]) # 8.0