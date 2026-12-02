# TOPICS-OPERATORS AND CONDITIONAL STATEMENTS

# 1. Store **72** as a student’s marks and display it. Assign **75** to the same variable and display it again.
a = 72
a = 75
print(a)
# 2. A student answered **8** questions correctly and earned **4** marks per correct answer. Add **5** bonus marks, subtract a **2**-mark penalty, and display the final score.
ans = 8
per_correct_ans = 4
bonus = 5
penality = 2
print(ans*per_correct_ans + bonus - 2)
# 3. There are **23** chocolates, and each packet holds **5**. Use `/`, `//`, and `%` to display how many packets’ worth you have, how many complete packets you can fill, and how many chocolates are left.
chocolates = 23
packet = 5
print(chocolates / packet)
print(chocolates // packet)
print(chocolates % packet)
  
# 4. A square has a side length of **6**. Use the power operator to calculate and display its area.
lenght = 6
print(lenght*2)

# 5. A certificate requires at least **40 marks** and **75% attendance**. Use `and` to check whether a student with **72 marks** and **70% attendance** qualifies. Run it again with **75% attendance**.
marks = 40
attendence = 70
if marks>=40 and attendence==75:
    print('Qualified')
else:
    print('Not Qualified')

# 6. A practice session is open to students who score at least **80** on either of two tests. Use `or` to check whether a student who scored **75** and **85** can join.
test1 = 75
test2 = 85
if test1 > 80 or test2 >80:
    print('Join')
else:
    print('Not join')

# 7. Store `False` in a variable called `submitted`. Use `not` to display whether the assignment is pending. Change `submitted` to `True` and run it again.
Submitted = False
print(not Submitted)

# 8. A workshop list contains **Raju, Anita, and Arun**. Use `in` to check whether **Anita** is registered.
registered_names = ['Raju','Anitha','Arun']
if 'Anitha' in registered_names:
    print('Name exist in register')
else:
    print('Name not register')

# 9. A waiting list contains **Meena** and **John**. Use `not in` to check whether **Varun** is absent from the list.
names = ['Meena','John']
print('absent','varun' not in names)

# 10. Create a dictionary with the keys **name**, **age**, and **marks**. Use membership operators to check whether **marks** is a key and whether **section** is absent.
members = {
    'name': 'shaik',
    'age': 23,
    'marks':80 
}
print('marks' in members)
print('section' not in members)

# 11. Use `if` to display **“Distinction”** only when the score is at least **80**. Test your program with **85** and **75**.
score = 80
if score >75 or score > 85:
    print('distinction')
else:
    print('not distinction')

# 12. Use `if/else` to display **“Passed”** for a score of at least **40** and **“Failed”** otherwise. Test your program with **39** and **40**.
marks = 40
if marks >=40:
    print('passed')
else:
    print('not passed')

# 13. A certificate requires at least **40 marks** and **75% attendance**. Use `if/else` and `and` to display **“Eligible”** or **“Not eligible”** for a student with **65 marks** and **74% attendance**. Run it again with **75% attendance**.
marks = 40
attendence = 75
if marks>=40 and attendence >=75:
    print('Eligible')
else:
    print('Not Eligible')

# 14. A registration list contains **Raju, Ram, and Anita**. Use `if/else` and a membership operator to check for **Meena**. Display **“Registration found”** if she is in the list or **“Registration not found”** otherwise.
registration_list = ['Raju','Ram','Anitha']
if 'Meena' in registered_names:
    print('Registration Found')
else:
    print('Registration Not Found')

# 15. Use `if/elif/else` to display **“Distinction”** for marks of **80 or more**, **“Pass”** for marks from **40 to 79**, and **“Fail”** for marks below **40**. Test **85, 80, 79, 40, and 39**.
marks = 39
if marks >=40:
    print('Pass')
elif marks >=80:
    print('Distinction')
else:
    print('Fail')

# 16. A student scored **38** and received **3** bonus marks. Calculate and display the total. Then display **“Passed”** or **“Failed”** using **40** as the pass mark.
score = 38 
bonus = 38
total = score + bonus
if total >= 40:
    print('Passed')
else:
    print('fail')

# 17. Use a ternary expression to save **“Pass”** or **“Fail”** based on whether the score is at least **40**. Display the result for a score of **65** and run it again with **35**.
result = 40
result = 'Pass' if result >=40 else 'Fail'
print(result)

# 18. A list contains **Raju** and **Anita**. Use a ternary expression to save **“Registered”** or **“Not registered”** based on whether **Arun** is in the list. Display the saved result.
Registers = ['Raju','Anitha']
result = 'Registered' if 'Arun' in Registers else 'Not registered'
print(result)

# 19. A student can join a workshop if they are **18 or older** or have **parental permission**. Use `if/else` and `or` to check whether a **17-year-old** with permission can join. Run it again without permission.
student_age = 18
has_permission = True
if student_age >=18 or has_permission:
    print('can join with permission')
else:
    print('without permission ')

# 20. An assignment has a submission status of `False`. Use `if` and `not` to display **“Please submit your assignment”** when it is pending. Change the status to `True` and run it again.
Submission_status = False
if not Submission_status:
    print('Submitted')
else:
    print('Please submit your assignment')