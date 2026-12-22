#creating a set
set1 = {1,2, "hi", (4,5)}
print(set1)
print(type(set1))  #<class 'set'>

#finding length
print(len(set1))         # length = 4 , bcoz it counted tuple as a single element

tup1 = ("method", 2, "of", "creating", "set")
set2 = set(tup1)
print(set2)

# important concept of elements of set creation
# {} agar iss method se set bnaoge toh ismein mutable types nhi aa skte, example
# set_trial = {4, 5, ["a", "b"]}
# print(set_trial)                    #TypeError: unhashable type: 'list'

#but agar tum alag se list bnakr set() function ke through daloge toh accept kr lega
set3 = set(["lets", "try"])
print(set3)                   #same concept h as of set2 example


# functions or operations in set

# 1. union or combination or |
set_union = set1.union(set2)
all_union = set1.union(set2, set3)
print(set_union, all_union)  


# 2. intersection or &
print(set1.intersection(set2))
print(set2 & set3)                #empty set - nothing in common

# 3. symmetric difference - complement of intersection or ^
print(set1.symmetric_difference(set2))

# 4. difference 
a = {1, 2, 3}
b = {2, 3, 4}
d = a.difference(b)
print(d)

# 5. clear() - deletes every element of set
set3.clear()
print(set3)   
# Note - clear() krne se elements ke jo references the heap mein set ke andar, vo khali ho jate h, None return krta h 
# lekin heap mein khali set rhega hi aur stack mein set ke name ka variable ka reference rhega hi, agar hamein stack mein
#  reference ko bhi udana h toh use del(set3), lekin heap mein manually nhi delete kr skte

# 6. Adding and updating a set
set2.add(10)
print(set2)

s = {'g', 'e', 'e', 'k', 's'}
t = ('f', 'o')
l = ['a', 'e']

s.add(t)           # ye direct ek element ke form mein add ho  jaega tuple
s.update(l)        # ye one by one element ko todke add hoga
print(s)            # {'e', 'k', 's', 'g', 'a', ('f', 'o')}

# concept of frozenset
set_initial = set({"name": "milan", "nature": "dont care"})
print(set_initial)

'''ye glt code h aise nhi krte iska syntax, sahi neeche likha h
set_frozen = frozenset(2, 3, 4 ,5, 6, 7)
print(set_frozen)'''

f = frozenset(["apple", "banana", "orange"])
print(f)     # frozenset accepts a sibgle argument

#try to add in both sets
set_initial.add(11)
# f.add("grape")         nothing can  be added afterwards

print(set_initial)
print(f)