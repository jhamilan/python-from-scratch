#creating a tuple

tup_1 = (1,2,3,4,5)
print(tup_1)
print(type(tup_1))                 #<class 'tuple'>

tup_2 = 10,                        #tuple of a single element with trailing comma
print("tuple: ", tup_2, "datatype: ", type(tup_2))

list_1 = ["a", 31, {"keys_0": "values_0"}]
tup_3 = tuple(list_1)
print(tup_3)


#accessing an element from tuple
print(tup_1[2])
# print(tup_1[5])              #IndexError


#concatenation of tuples
girl_1 = ("babe", "dont", "worry")
girl_2 = ("i", "trust", "you")

sentence = girl_1 + girl_2
print(sentence)

#deletion of a tuple - whole tuple bcoz its immutable - element cant be deleted
del tup_3
# print(tup_3)          # NameError: name 'tup_3' is not defined.


# concept of packing and unpacking
#packing - simply data bnana tuple form mein

packing_tuple = ("python", 2 , "day_2")
print(packing_tuple)

# unpacking - just unwrapping that tuple and giving it to different variables
a, b, c = packing_tuple
print(a)
print(b)
print(c)
# great, now each variable has one value from tuple

# unpacking too many values in middle using asteriks *
ast_tuple = (1,2,3,4,5,6,7,8,9)

first, *middle, last = ast_tuple
print(first)
print(middle)           #[2, 3, 4, 5, 6, 7, 8]
print(last)

# NOTE: when we use asteriks, all the values comes in form of list
print(type(middle))     #<class 'list'>

# Swapping trick (pack + unpack in one line)
c, d = 10, 20
c, d = d, c
print(c, d)                      # Output: 20 10


# tuple slicing and reversing
avengers_doomsday = ("i", "wanna", "watch", "doomsday", "but", "i", "dont", "have", "money")

print(avengers_doomsday[2:6])
print(avengers_doomsday[:3])
print(avengers_doomsday[5:])
print(avengers_doomsday[::2])       #example of stepping
print(avengers_doomsday[::-1])      #exammple of reversing