# Topic 1 — Data Types

# 1. Display the type of each value: -12, 0, 12.0, and the text "-12".
values = [-12,0,12.0,"-12"]
for value in values:
    print('type of value :',type(value))
# 2. A download took 4.75 seconds. Store the time as a number,
# then store "4.75 seconds" as text. Display the type of each.
times = [4.75, '4.75']
for time in times:
    print('type of time:',type(time))
# 3. Create a complex number with real part 4 and imaginary part -3.
#    Display the two parts separately.
complex = 4-3j
print('real part is :',complex.real)
print('imaginary part is :',complex.imag)
# 4. Store False in a variable and display its type. Assign the text
#    "False" to the same variable and display its type again.
variable = False
print(type(variable))
variable = 'Fasle'
print(type(variable))
# Topic 2 — Boolean Values and Comparison Operators

# 5. A shop has 8 notebooks in stock, and a customer wants 10.
#    Display whether the stock is enough to fill the order.
stock = 8
customer = 10
if stock == customer:
    print("stock is available")
else:
    print('stock is enough to fill the order')

# 6. Two boxes each weigh 5 kg. Display whether their weights are
#    equal and whether their weights are different.
box1 = 5
box2 = 5
if box1 == box2:
    print('weight are equal')
else:
    print('weight are not equal')
# 7. A file is 12 MB. The upload limit is 12 MB. Display whether the
#    file size is within the limit, including the limit itself.
file_MB = 12
upload_limit_MB = 12
if file_MB == upload_limit_MB:
    print('limit available') 
else:
    print('limit exceeds')
# 8. Two tasks took 6 seconds and 9 seconds. Display whether the first
#    task took less time and whether the second task took more time.
task1_sec = 6
task2_sec = 9
if task1_sec > task2_sec:
    print('task1 take longer than task1')
else:
    print('task2 take longer than task1')
# Topic 3 — Sequences: Indexing, Slicing, and Length

# 9. Store the months May, January, March, and July in that order.
#    Display the list and then display the item at index 2.
months = ['may','january','march','july']
print(months)
print(months[2])
# 10. Store 45, 60, 75, 90, and 100 in a list. Use a negative index
#     to display the second-last value.
list = [45,60,75,90,100]
print(list[-2])
# 11. Store 12, 24, 36, 48, and 60 in a list. Use a slice to display
#     the values from the second through the fourth item.
list = [12,24,36,48,60]
print(list[2:5])
# 12. Store five city names in a list. Display the number of items
#     and a slice containing every city except the first one.
cities = ['Hyderabad','Bangalore','chennai','mumbai','kolkata']
print(cities)
print(cities[1:])

# DAY 3

# Topic 1 — Strings

# 13. Use the file name "report.pdf". Display the part before the dot
#     and the three letters after the dot using slices.
file = 'report.pdf'
print(file[:6])
print(file[7:])
# 14. Store "weekly" and "report" as separate strings. Join them with
#     a hyphen between them and display the result.
str1 = 'weekly'
str2 = 'report'
print(str1+'-'+str2)
# 15. Use the text "The room is blue". Replace "blue" with "green".
#     Save the result separately and display both strings.
str3 = 'The room is blue'
print(str3.replace('blue','green'))
# 16. Start with the text "cat dog cat". Replace every "cat" with
#     "bird" and display the result.
str4 = 'cat dog cat'
print(str4.replace('cat','bird'))
# 17. Use the text "internship". Display its second-last character
#     and its total number of characters.
text = 'internship'
print(text[-2], len(text))

# Topic 2 — List CRUD and Methods

# 18. Create a list containing "notes.txt" and "report.pdf". Add
#     "photo.png" at the end and display the resulting list.
files = ['notes.txt','report.pdf']
files.append('photo.png')
print(files)
# 19. A queue contains Neha, Kiran, and Asha, in that order.
#     Insert Dev before Kiran and display the resulting queue.
queue = ['Neha','Kiran','Asha']
queue.insert(1,'Dev')
print(queue)
# 20. One list contains Monday and Tuesday. A second list contains
#     Wednesday and Thursday. Add the days from the second list to
#     the end of the first as separate items in one operation.
list1 = ['Monday','Tuesday']
list2 = ['Wednesday','Thursday']
print(list1+list2)
# 21. A list contains tea, coffee, tea, and juice. Find the first
#     index of tea and count how many times tea appears.
shop = ['tea','coffee','tea','juice']
print('index of tea : ',shop.index('tea'),':','Repeation of tea :',shop.count('tea'))
# 22. A list contains the marks 72, 58, and 86. Correct 58 to 68 by
#     its position and display the list.
marks = [72, 58, 86]
marks[1] = 68
print(marks)

# 23. Store 42, 17, 35, and 60 in a list. Sort it from lowest to
#     highest and display it. Reverse that sorted list and display it.
list = [42,17,35,60]
list.sort()
print(list)
# 24. A shopping list contains milk, bread, milk, and eggs. Remove
#     only the first milk by value and display what remains.
shop = ['milk','bread','milk','eggs']
shop.remove('milk')
print(shop)
# 25. Store Delhi, Pune, and Kochi in a list. Remove the first city
#     and display both the removed city and the remaining list.
cities = ['delhi','pune','kochi']
cities_removes = cities.pop(0)
print(cities)
print(cities_removes)

# 26. Store red, blue, green, and yellow in a list. Delete the two
#     middle colours using one del statement and display the list.
colors = ['red','blue','green','yellow']
del colors[1:3]
print(colors)
# 27. Store three file names in a list. Use clear() to empty it,
#     then display the empty list and its length.
files = ['file.txt','demo.py','demo.html']
files.clear()
print(len(files))
print(files)

# Topic 3 — Tuples

# 28. Store the screen dimensions 1280 and 720 in a tuple. Display
#     its type, the height using a negative index, and its length.
dimension=1280,720
print(type(dimension))
print(dimension[-2])
# 29. Store 12, 15, 12, and 18 in a tuple. Display a slice containing
#     the middle two values. Find the first index of 12 and count
#     how many times it appears.
tuple = 12,15,12,18
print(tuple[1:3])
print(tuple.index(12))
print(tuple.count(12))
# 30. Create a one-item tuple containing "Monday". Display the tuple
#     and its type.
tuple = ('monday')
print(tuple)
print(type(tuple))
# 31. Store the coordinates 5, 8, and 12 in a tuple. Make a new
#     tuple with the middle value changed to 10. Keep the other
#     entries in the same order and display both tuples.
coordinates = 5,8,12
new_coordinates = coordinates[:1] + (10,) + coordinates[2:]
print("Original tuple:", coordinates)
print("New tuple:", new_coordinates)
