#creating a dictionary
dict_1 = {"one": 1, "two": 2}
print(dict_1)
print(type(dict_1))         #<class 'dict'>

#can also be created by dict() constructor
dict_2 = dict(name= "milan", age = 21)
print(dict_2)

#concept of shallow and normal copy
dict_3 = {"a": 1, "b": 2, "c": 3}
print("original dictionary: ", dict_3)

#reference copy of dict3
ref_dict3 = dict_3

#shallow copy of dict_3
shallow_dict3 = dict_3.copy()

#changing each
shallow_dict3["b"] = 20           # ismein change nhi hoga, bcoz shallow copy h
print(dict_3)

ref_dict3["a"] = 10               # ismein original bhi change ho jaega, bcoz reference copy h original ki
print(dict_3)


#accessing items - through keys and get()
print(dict_2["name"])
print(dict_1.get("one"))

# special feature of get(), any msg can also be passed if key not found
print(dict_3.get("d", "Key/Vlaue not found"))              #output - Key/Vlaue not found

#nested dictionary
employees = {
    "employee1": {"name": "sam", "work": "non-tech"},
    "employee2": {"name": "michalle", "work": "data analyst"},
    "CEO": {"name": "milan", "work": "leading whole team"}
}

print(employees.get("CEO", {}).get("name"))             # output: milan
print(employees["employee2"]["work"])                   # output: data analyst

# adding/updating dictionary
dict_3["d"] = 4
print(dict_3)

dict_3["a"] = 1
print(dict_3)

#removing anything from dict - del, pop(), popitem() and clear()
del dict_3["b"]
print(dict_3)

value_deleted = dict_1.pop("one")
print(value_deleted)
print(dict_1)

#baki bhai syntax hi h dono ka - dekh lo nb mein thak gyi main