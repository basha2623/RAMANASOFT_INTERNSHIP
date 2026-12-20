
# DAY 3 — STRINGS, LIST OPERATIONS, AND TUPLES

# Topic 1 — Strings: Indexing, Slicing, Concatenation, and replace()

# 15. From the word "Python", display the first character, the last
#     character, and the number of characters.
word='Python'
print(word[0],word[-1])
# 16. Take a slice of "Python" that gives "yth" and display it.
print(word[1:4])
# 17. Store "Raju" and "Kumar" separately. Join them with one space
#     and display the full name.
a='raju'
b=' kumar' 
print(a+b)
# 18. Start with "Raju Kumer". Use replace() to correct the surname to
#     "Kumar". Save the result separately and display both strings.
a = "Raju Kumer"
print(a.replace('e','a'))
# 19. In the text "red red blue", replace every "red" with
#     "green". Display the new text.
a = 'red red blue'
b = str(a.split())
print(b.replace('red','green'))
print()

# Topic 2 — List CRUD: Create, Read, Update, and Delete

# Create and add
# 20. Create a list containing Raju and Ram. Add Arun at the end
#     and display the list.
l=['raju','ram']
l.append('arun')
print(l)
# 21. Create a list containing Raju, Ram, and Arun. Insert Anita
#     immediately before Ram and display the list.
l=['raju','ram','arun']
l.insert(1,'anitha')
print(l)
# 22. Start with a list containing Raju and Ram. Add Anita and Arun
#     as separate items using one call to extend(). Display the list.
l=['raju','ram']
l.extend(['anitha','arun'])
print(l)

# Read
# 23. Create a list containing Ram, Anita, Ram, and Arun. Find the
#     index of the first Ram and count how many times Ram appears.
l=['ram','anitha','ram','arun']
print(l.count('ram'))
# 24. Store 70, 85, 90, and 75 in a list. Display the second mark,
#     a slice containing the first two marks, and the list's length.
store = [70,85,90,75]
print(store[1])
print(store[:2])
print(len(store))
# Update
# 25. Create a list containing Raju, Ram, and Anita. Replace Ram
#     with Ramesh using its position. Display the list and its length.
l=['raju','ram','anitha']
l[1] = 'ramesh'
print(l)

# 26. Put 80, 65, 90, and 75 in a list. Sort the marks from lowest
#     to highest and display the list.
l=[80,65,90,75]
l.sort()
print(l)
# 27. Create a list containing 80, 65, and 90 in that order. Reverse
#     its current order and display the list.
l=[80,65,90]
l.reverse()
print(l)
# Delete
# 28. Create a list containing Ram, Anita, Ram, and Arun. Remove the
#     first Ram by value and display the remaining names.
l = ['ram','anitha','ram','arun']
l.remove('ram')
print(l)
# 29. Create a list containing Raju, Ram, and Anita. Use pop() to
#     remove the item at index 1. Display the removed item and the list.
l=['raju','ram','anitha']
l.pop(1)
print(l)
# 30. Create a list containing Raju, Ram, and Anita. Use pop() with
#     no index. Display the removed item and the remaining list.
l=['raju','ram','anitha']
l.pop()
print(l)
# 31. Create a list containing Raju, Ram, Anita, and Arun. Use one
#     del statement with a slice to delete the first two names.
#     Display the remaining list.
l=['raju','ram','anitha','arun']
del l[:2]
print(l)
# 32. Create a list with three names. Empty it using clear(), then
#     display the list and its length.
l =['shaik','khaleel','basha']
l.clear()
print(l)

# Topic 3 — Tuples: Creation, Reading, and Immutability

# 33. Store 1920 and 1080 in a tuple. Display the type, the first
#     value, the last value, and the length.
t = (1920,1080)
print(type(t))
print(t[1],t[-1])
print(len(t))
# 34. Create a tuple containing 80, 90, 80, and 75. Use a slice to
#     display the last two scores as a tuple.
t = 80,90,80,75
print(t[-2:])
# 35. Use a tuple containing 80, 90, 80, and 75. Count how often
#     80 appears and find the index of its first occurrence.
t = 80,90,80,75
print(t.count(80))
print(t.index(80))

# 36. Create a tuple containing only the score 80. Display the
#     tuple and its type.
t = 80,
print(type(t))

# 37. Start with a tuple containing 70, 85, and 90. Create a new
#     tuple with the first score corrected to 75 and the other
#     scores in the same order. Display both tuples.

scores = 70, 85, 90
new_scores = (75,) + scores[1:]
print(scores)
print(new_scores)
