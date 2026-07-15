print("Tuples in Python")
print("Orderes: Maintain the order of the data insertion")
print("Haterogenous: Tuples are contains data of types")
print("Contains duplicate: Allows duplicates data")

print("len()- Returns the total number of elements in a tuple")

l = (0,1,8,7,3,62,3,4)
print(len(l))

#max() - Returns the largest element in a tuple
print(max(l))

#min() - Returns the smallest element in a tuple
print(min(l))

#sum() - Returns the sum of all numeric elements
print(sum(l))

#any() - Returns True if at least one element is true
print(any(l))

#all() - Returns True if all elements are ture.
print(all(l))

#sorted() - Returns a sorted from the tuple elements
print(sorted(l))


#tuple() - Converts an iterable object into a tuple
print(tuple(l))


#Tuple Packing in Python
b= 1,2.0, 'three'
print(b)

#Tuples Unpacking in Python
percentages = (99,95,90,89, 93,96)
a,b,c,d,e,f = percentages
print(c)

#Tuples operation 

#Indexing - Accessing a specific element in a tuple using its position.
t= (10,20,30)
print(t[1])

#Slicing - Extracting a portion of tuple using a range of indexes.
t=(10,20,30,40)
print(t[1:3])

#Concatenation - joining two tuples together using +.
t1 = (1,2)
t2 = (3,4)
print(t1+t2)

#Repetitions - Repeating tuple elements multiple times using *.
print(t*3)

#Membership in Tuples - Checking whether an element exits in a tuple using in.
f=(10,20,30)
print(20 in t)

#Comparison - Comparing tuples element by element using comparision operations.
print(t1<t2)
