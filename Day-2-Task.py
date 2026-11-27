# DAY 2 — DATA TYPES, COMPARISONS, AND SEQUENCES

# Topic 1 — Data Types and type()

# 1. Display the Python type of each value: 25, 25.0, the text "25",
#    and the Boolean value True.
a = [25,25.0,"25",True]
for i in a:
    print(type(i))
# 2. Create a complex number with real part 10 and imaginary part 5.
#    Display its type, its real part, and its imaginary part.
a =10+5j
print(type(a))
print(a.real)
print(a.imag)
print()
# 3. Display the types of the Boolean value False and the text "False".
print(type(False))
print(type("False"))
print()
# 4. Give a variable the number 10 and display its type. Give the same
#    variable the text "Ten" and display its type again.
a = 10
print(type(a))
a = 'Ten'
print(type(a))
print()
# Topic 2 — Boolean Values and Comparison Operators

# 5. Two students scored 75 and 60. Display whether the scores are equal.
score =[75,60]
if score[0]==score[1]:
    print('score are equal')
else:
    print('score are not equal')
# 6. Two files are 8 MB and 5 MB. Display whether their sizes are different.
file1 = "8MB"
file2 = "5MB"
if file1==file2:
    print('size is same')
else:
    print('size is different')
# 7. Ravi is 20 and Anita is 22. Display whether Ravi is younger than Anita
#    and whether Anita is older than Ravi.
ravi = 20
Anitha = 22
if ravi>Anitha:
    print("ravi older than Anitha")
else:
    print("Anitha older then ravi")
# 8. A student scored 40 and the pass mark is 40. Display whether the
#    score is greater than or equal to the pass mark.
std_score=40
pass_marks = 40
if std_score > pass_marks:
    print('score is greater than pass marks')
else:
    print('score is equal to marks ')

# 9. A bag weighs 15 kg and the limit is 15 kg. Display whether the bag's
#    weight is less than or equal to the limit.
bag_weight = 15
limit = 15
if bag_weight > limit:
    print('bag weight above limit')
else:
    print('bag weight equal to limit')
# Topic 3 — Order, Indexing, Slicing, and Length

# Use these names in order for questions 10–14:
# Raju, Ram, Krishna, Arun, John.

# 10. Store the names in a list and display them in the given order.
names = ['raju','ram','krishna','shaik','basha']
print(names)
# 11. Display the third name using a positive index.
print(names[2])
# 12. Display the second-last name using a negative index.
print(names[-2])
# 13. Use one slice to display the first three names, then another
#     slice to display the last two names.
print(names[:3],names[:1:-1])
# 14. Display the total number of names. Then display the first name
#     using indexing and a one-item list containing it using slicing.
#     Show the type of both results.
print(len(names))
print(names[0])
