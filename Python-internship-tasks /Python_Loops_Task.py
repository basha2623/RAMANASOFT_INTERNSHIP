# PYTHON LOOPS 
# Today's Assignment


# BASIC FOR LOOP

# 1. Print the numbers from 1 to 20 using a for loop.
for n in range(1,21):
    print(n)

# 2. Print the numbers from 20 down to 1 using a for loop.
for n in range(1,20,-1):
    print(n)

# 3. Print all even numbers between 1 and 50 using a for loop.
for n in range(2,51,2):
    print(n)

# 4. Print all odd numbers between 1 and 30 using a for loop.
for n in range(1,51,2):
    print(n)

# 5. Given a list of names, use a for loop to print each name on a separate line.
#    Example list: ["Asha", "Ravi", "Meena", "Kiran"]
list = ["Asha", "Ravi", "Meena", "Kiran"]
for names in list:
    print(names)

# RANGE() AND CALCULATIONS

# 6. Print the numbers from 5 to 15 using range().
for n in range(5,16):
    print(n)
# 7. Print the multiples of 3 from 3 to 30 using range() with a step.
for n in range(31):
    print(f'{3} * {n} = {3 * n}')
# 8. Ask the user for a number and print its multiplication table from 1 to 10.
num = int(input("Enter a number: "))

print(f"\nMultiplication table of {num}:")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
# 9. Find the sum of numbers from 1 to 100 using a for loop.
number = int(input('Enter a number :'))
total = 0
for num in range(number+1):
    total +=num
print(total)
# 10. Count how many vowels are present in a word entered by the user.
word = input('Enter the word :')
vowels = ['a','e','i','o','u']
count = 0
for i in word.lower():
    if i in vowels:
        count +=1
print(count)

#WHILE LOOP

# 11. Print the numbers from 1 to 10 using a while loop.
n = 0
while n<10:
    print(n)
    n +=1


# 12. Print a countdown from 10 to 1 using a while loop, then print "Time's up!".
n = 10
while n>0:
    print(n)
    n-=1
print('times up!')
# 13. Ask the user to enter numbers repeatedly. Stop when the user enters 0.
n = int(input('Enter the number :'))
while n!=0:
    print('Stop your enters zero',n)
    n = int(input('enter a number :'))
print('Stopped')

# 14. Keep asking the user to enter a password until they enter "python123".
#     Then display "Login successful!".
password = input('Enter the password :')
while password.lower() != 'python123':
    password = input('password not match (enter password) :')
print('Loggin Successful!')

#BREAK, CONTINUE AND PASS

# 15. Print numbers from 1 to 10, but stop the loop when the number reaches 7.
#     Use break.
# using while loop
n1 = 0
while n1<12:
    print(n)
    n1 +=1
    if n1==7:
        break
print('stop')
# for loop
n2=10
for i in range(n):
    if i==7:
        break
    else:
        print(i)
print('number matches to 7')

# 16. Print numbers from 1 to 10, but skip 5.
#     Use continue.
n = 0
while n <11:
    n +=1
    if n==5:
        continue
    print(n)
print('Skipped 5')   
# 17. Write a for loop that uses pass as a placeholder, then print
#     "Program completed" after the loop.

for i in range(10):
    pass
print('program completed')

#NESTED LOOPS

# 18. Use nested loops to display 3 rows, with 4 numbers in each row.
#     Display the row number and the number within that row.
for i in range(1,4):
    print(i,end=' ')
    for j in range(1,5):
        print(j, end =' ')
    print()
for row in range(1, 4):
    print(f'Row {row} :', end=" ")
    for num in range(1, 5):
        print(num, end=" ")
    print()
# 19. Use nested loops to print this pattern:
#     *
#     * *
#     * * *
# for i in range(1,4):
    for j in range(i):
        print('*',end =' ')
    print()
# 20. Use nested loops to print this pattern:
#     1
#     1 2
#     1 2 3
#     1 2 3 4
for i in range(1,5):
    for j in range(1,i+1):
        print(j, end = ' ')
    print()
