#input and ouput
x = 10
print(x)
print(type(10))
#class here is 'int' 

#now difference between an identifier and a variable - both are used for identification and storing

#variable - container or memory space where we store any data or value
y = "milan" #"y" ek variable bhi h aur identifier bhi



#identifier - kisi bhi cheez ka naam, jisse hum uss value ko pehchante h, chahe wo variable ka naam ho, function ka naam 
# ho, ya class ka naam ho.
def greet(): 
    print("hello")
    #yahan greet ek identifier h but variable nhi ------->> IMP
greet() #calling the function


# implicit line continuation - done only with {}, [], ()
numbers = [
    1,2,3,
    4,
    5,6
]
print(numbers) #ek sath aaenge


#explicit line continuation - done by \
total = 1+2+3 + \
        4 \
        + 5
print(total)



# split() method - examples - applicable only on strings
girl_to_girl = ("Be self independent as fuck gurls")
print(girl_to_girl.split())         # divided the string by spaces as seperator

# numbers_1 = [1,2,3,4,5]
# print(numbers_1.split(','))  #AttributeError: 'list' object has no attribute 'split'


number_as_str = "1 , 2, 3, 4"
print(number_as_str.split(','))

#concept of maxsplit parameter
print(girl_to_girl.split(' ' , 2))  #specified number tak pahunch ke aage ka ek hi string mein dikhega


#taking input from user

#name = input("Enter your name dear: ")
#age = int(input("Enter your age without worry: "))
#colours = input("Enter any two fav colours: ")
#print(name, age, colours.split())

# cool everything is correct yayy


#concept of == and is

#immutable
a = 5
b = 5
print(a == b)   #true
print(id(a) == id(b))        #true
print(a is b)   #true

#mutable - list, dictionary
list1= [1,2,3]
list2 = [1,2,3]
print(list1 == list2)   #true
print(id(list1) == id(list2))     #false
print(list1 is list2)   #false


''' == compares object values.
    is compares object identities.'''

#if i modify list1, it will not affect list2 bcoz both have different addresses in heap memory, diff objects formed
list1.append(4)
print(list1)     #[1, 2, 3, 4]
print(list2)     #[1, 2, 3]




#example of global keyword
def f():
    global s               # Python ko bola: bahar wale global 's' ko hi use karna hai
    print(s)               # Output: I love Geeksforgeeks
    
    s = "Me too."          # Global 's' ki value directly update ho gayi
    print(s)               # Output: Me too.

# Global scope
s = "I love Geeksforgeeks"
f()
print(s)                   # Output: Me too. (Global variable khud change ho chuka hai!)


# example -2

some_variable = "obsessed"

def g():
    print("inside g() : ", some_variable )

def h():
    some_variable = "local variable formation"
    print("inside h() :", some_variable)

def i():
    global some_variable
    some_variable = "global variable will be changed"
    print("inside i(): ", some_variable)

print("global before execution: ", some_variable)
g()
print("after execution g(): ", some_variable)
h()
print("after execution h(): ", some_variable)
i()
print("after execution i(): ", some_variable)


'''output
global before execution:  obsessed
inside g() :  obsessed
after execution g():  obsessed
inside h() : local variable formation
after execution h():  obsessed
inside i():  global variable will be changed
after execution i():  global variable will be changed'''

# keywords in python
''' The list of keywords are: 
['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 
'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass',
 'raise', 'return', 'try', 'while', 'with', 'yield']'''