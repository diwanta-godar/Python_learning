# A list is a built-in Python data structure used to store multiple items in a single variable.

lst = [2, 3, [45, 65]]
print(type(lst))
print(len(lst))
print(lst)

#slicing
#Slicing is the process of extracting a portion (or subset) of a sequence, such as a list, string, or tuple, by specifying a range of indices.
#[start:stop:step]

my_list=[10,20,30,40,50,60]
#Q1: [20,30,40]
print(my_list[1:4])

#Q2 [40,50,60]
print(my_list[3:8])

#Q3: [10,20,30]
print(my_list[0:3])

#Q4: [10,30,50]
print(my_list[0:5:1])

#append
#append() is a list method used to add a single element to the end of a list.
my_list.append("name")
print(my_list)

#extend
#extend() is a list method used to add all elements from another iterable (such as a list, tuple, or string) to the end of an existing list.

lst2 = ["Ram", "Hari", "Kopila"]
my_list.extend(lst)
print(my_list)

print(my_list.index(30))
print(my_list)

#insert
#insert() is a list method used to add an element at a specific position (index) in a list.
my_list.insert(2,"hello, pidit")
print(my_list)

#remove
#Removes the first occurrence of a specified value from the list.
my_list.remove(30)
print(my_list)


#pop
#Removes and returns the element at the specified index.

#If no index is given, it removes the last element.

my_list.pop(2)
print(my_list)

# clear()
#Removes all elements from the list.

my_list.clear()
print(my_list)

#count()
#Returns the number of times a value appears in the list.

data=[10,30,50,60,30,30]
print(data.count(10))
print(data)



#difference between pop and remove
#| `pop()`                                                | `remove()`                                                |
#| ------------------------------------------------------ | --------------------------------------------------------- |
#| Removes an element by **index**.                       | Removes an element by **value**.                          |
#| Returns the removed element.                           | Does **not** return the removed element (returns `None`). |
#| If no index is given, it removes the **last** element. | You must specify the value to remove.                     |
#| Raises **IndexError** if the index is out of range.    | Raises **ValueError** if the value is not found.          |




#sort 
#Sorts the list in ascending order by default.

data = [10,30,50,60,30,30]
data.sort()
print(data)

#reversal
#Reverses the order of the elements in the list.

data.reverse()
print(data)


#copy
#Creates a shallow copy of the list.
data1= data.copy()
print(data1)


lst= [[1,2,3,4],[5,6,7]]
lst1 = lst
print(lst)
print(lst1)

lst3 = [[1,2,3], [4,5,6]]
lst4 = lst3.copy()

lst3[1][1] = 100
print("original")
print(lst3)
print("copy")
print(lst4)


import copy
lst5 = [[1,2,3], [4,5,6]]
lst6 = copy.deepcopy(lst5)
lst5[1][2] = 100
print("orignal")
print(lst5)
print("copy")
print(lst6)



data_new = [1,2,3,4,5]
data_new.append(6)
print(data_new)



data_new.append(7)
print(data_new)


data_new.pop()
print(data_new)


data = []
print(data)

a = input("Enter a name:")
data.append(a)
print(data)

b = input("Enter a address:")
data.append(b)
print(data)


data.pop()
print(data)

data.pop()
print(data)
