# list1 = [1, 2, 3, 4, 5, 6, 7]
# print(list1)
# print(list1[-5])
# print(type(list1))
# # print(list1[-80])
# print(len(list1))

# list5 = ["apple", 54, 71.3, False, "Orange", True, 21, 13.8]
# print(isinstance(list5[-1], float))

# a = [1, 2, 3, 4, 5]
# print(a[0:4])
# print(a[3:4])
# print(a[2:4])

# #append
# list5 = ["apple", 54, 71.3, False, "Orange", True, 21, 13.8]
# list5.append("hello")
# print(list5)

# data = []
# data.append(1, 2)
# print(data)

#insert
data2 = ["apple", 54, 71.3, False, "Orange", True, 21, 13.8]
data2.insert(0,"iphone")
print(data2)

#extend
a = [1, 2, 3, 4, 5]
b = [6, 7]
print(a.extend(b))
print(b.extend(a))

a = [1, 2]
b = [4, 5]
b.extend(a)
print(b)
a.extend(b)
print(a)

#concat
a = [1, 2]
b = [4, 5]
c = a+b
print(c)
print(a, b)

data2 = ["apple", 54, 71.3, False, "Orange", True, 21, 13.8]
data2[0] = "updated"
print(data2)

list1 = ["apple", "mango", "strawberry", "watermelon", "kiwi"]
list1.append("papaya")
print(list1)

names = ["Ram", 2, "Hindu", 30.5, "Nepali"]
names.insert(1, "Sita")
print(names)

d = [9, 8, 4, 1, 2]
s = [4, 7, 4, 4, 8]
d.extend(s)
print(d)

#del
data2 = ["apple", 54, 71.3, False, "Orange", True, 21, 13.8]
del data2[0]
print(data2)

#remove
data2 = ["apple", 54, 71.3, False, "Orange", True, 21, 13.8]
data2.remove(71.3)
print(data2)

#pop
data2 = ["apple", 54, 71.3, False, "Orange", True, 21, 13.8]
data2.pop(0)
print(data2)
data2.pop()
print(data2)

#clear
data2 = ["apple", 54, 71.3, False, "Orange", True, 21, 13.8]
data2.clear()
print(data2)

#count
names = ["Ram", "Shyam", "Ram", "Hari", "Ram", "Sita", "Ram", "Rita", "Ram", "Gita"]
count_names = names.count("Ram")
print(count_names)

#reverse
names = ["Ram", "Shyam", "Hari", "Sita", "Rita", "Gita"]
names.reverse()
print(names)

#sort
names = ["Ram", "Shyam", "Hari", "Sita", "Rita", "Gita"]
names.sort()
print(names)
names.sort(reverse=True)
print(names)
