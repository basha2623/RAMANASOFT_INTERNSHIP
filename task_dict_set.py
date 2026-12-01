
# PART A — DICTIONARIES

# Create and read

# 1. Store Raju's name, age 24, and marks 85 in a dictionary. Display
#    his marks using the key "marks".
student = {'Name':'Raju','age':40,'marks':85}
print(student['marks'])

# 2. Create a dictionary with Anita's name and marks 90. Use get()
#    to read her section. Display "Section not assigned" if the key
#    is missing.
st2 = {'name':'Anitha','marks':90}
print(st2.get('section'))

# 3. Create a dictionary with Meena's name, age 21, and marks 88.
#    Display the keys, values, and key–value pairs separately using
#    keys(), values(), and items().
# Add and update
st3 = {'name':'Meena','Age':21,'marks':88}
print(st3.keys())
print(st3.values())
print(st3.items())



# 4. Create a dictionary with Arun's name and marks 78. Add a city
#    field with the value "Hyderabad" using key assignment. Display
#    the dictionary.
st4 = {'name':'Arun', 'marks':78}
st4['city']='hyderabad'
print(st4)
# 5. Create a dictionary with Raju's name. Use setdefault() to add
#    section A. Call it again for the same key with default section B.
#    Display the dictionary after each call.
st5 = {'name':'raju',}
st5.setdefault('section','A')
print(st5)
st5.setdefault('section','B')
print(st5)
# 6. Create a dictionary with Anita's name and marks 82. Change her
#    marks to 92 using key assignment. Display the record before
#    and after the correction.
st6 = {'Name':'anita','marks':82}
print(st6)
st6['marks']=92
print(st6)
# 7. Create a dictionary with Meena's name and marks 88. Use one call
#    to update() to change her marks to 95 and add section B. Display
#    the result.
st7 = {"name":'meena',"marks":88}
st7["marks"]=95
st7['setion']='B'
print(st7)

# Delete

# For questions 8–11, start with a fresh dictionary with these fields
# in this order: name = Raju, marks = 85, section = A, city = Hyderabad.
dict = {'name':'Raju','marks':85,'section':'A','city':'Hyderabad'}

# 8. Delete the section entry using del. Display the remaining record.
del dict['section']
print(dict)

# 9. Remove the marks entry using pop(). Display the returned value
#    and the remaining record.
dict.pop('marks')
print(dict)
# 10. Use popitem() once. Display the returned pair and the remaining
#     record.
dict.popitem()
print(dict)
# 11. Empty the dictionary using clear(). Display the dictionary
#     and its length.
dict.clear()
print(dict)
print(len(dict))

# PART B — SETS

# Create, read, and update

# 12. Store Raju, Anita, Raju, Arun, and Anita in a list. Convert it
#     to a set. Display the number of registrations in the list and
#     the number of unique names in the set.
dict1 = ['Raju','Anitha','Raju','Arun','Anitha']
dict2 = [1,2,3,4,5]
d = {}
for i in range(len(dict1)):
    d[dict2[i]]=dict1[i]
print(d)
# 13. Create an empty set. Use add() to add Kiran twice. Display how
#     many values the set contains.
d = set()
d.add("Kiran")
d.add("Kiran")
print(d)
# 14. Create a set with Raju, Anita, and Arun. Display whether Anita
#     is present and whether Meena is present.
names  = {'Raju','Arun','Arun'}
print('Anitha' in names)
print('Arun' in names)
# 15. Start with a set containing Raju and Anita. Use update() to add
#     Meena, John, and Raju in one call. Display the resulting set
#     and its length.
name = {'Raju','Anitha'}
name.update(['meena','john','Raju'])
print(name)

# 16. A set contains Raju, Anita, and Arun. Correct Arun to Varun.
#     Display whether Arun and Varun are present after the correction.
set = {"Raju", "Anita", "Arun"}

set.remove("Arun")
set.add("Varun")

print("Arun present:", "Arun" in names)
print("Varun present:", "Varun" in names)

# Delete

# 17. Create a set containing pen, pencil, and eraser. Use remove()
#     to delete pencil. Display the remaining values.
stationary = {'pen','pencil','eraser'}
stationary.remove('pencil')
print(stationary)

# 18. Create a set containing Delhi, Pune, and Kochi. Use discard()
#     with Mumbai. Display the set's length before and after the call.
cities = {'Delhi','Pune','Kochi'}
print(len(cities))
cities.discard('Mumbai')
print(cities)
print(len(cities))

# 19. Create a set containing notes.txt, report.pdf, and photo.png.
#     Use pop() to take out any one file name. Display the returned
#     file name and the files still waiting.
extension = {'notes.txt','report.pdf','photo.png'}
extension.pop()
print(extension)

# 20. Create a set containing red, green, and blue. Use clear()
#     and display the set's length.
set = {'red','green','blue'}
set.clear()
print(len(set))
