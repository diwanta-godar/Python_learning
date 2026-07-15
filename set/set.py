#Set in Python

#Unordered: Set doesn't maintain the order of the data insertion.
#Unchangeable: Set are immutable and we can't modify items.
#Heterogeneous: Set can contains data of all type 
#Unique : Set doesn't allows duplicates items 


#Creating a set

# Using curly brackets
#Using set() constructor

# | - Union
# & - Intersection
# - difference
# ^ - Symmetric Difference

#Python set operation 

A={1,2,3}
B={3,4,5}
print(A | B) # | - Union
print(A & B) # & - Intersection
print(A - B) # - difference
print(A ^ B) # ^ - Symmetric Difference

#Membership(in)- Checks whether an element exits in a set.
print(2 in A)

#Subset (<=) - Checks if all elements of one set exits in another set.
print(A <= B)