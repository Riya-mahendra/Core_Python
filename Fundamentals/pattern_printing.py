"""Rule
1. How many rows are there?
2. For each row, count: no. of spaces and stars
3. Is it increasing or decreasing?
4. Write the formulas"""



"""print * in (8,8) square form using for and while loop."""

for i in range(1,9):
    for j in range(1,9):
        print('*', end = ' ')
    print()


i = 0
while i < 8:
    j = 0
    while j < 8:
        print('*', end = ' ')
        j += 1
    i += 1
    print()
    

"""Print only borders of (8,8) square using for and while loop."""

for i in range(8):
    for j in range(8):
        if i == 0 or i == 8 - 1 or j == 0 or j == 8 - 1:
            print('*', end = ' ')
        else:
            print(' ', end = ' ')
    print()


i = 0
while i < 8:
    j = 0
    while j < 8:
        if i == 0 or i == 8 - 1 or j == 0 or j == 8 - 1:
            print("*", end = " ")
        else:
            print(" ", end = " ")
        j += 1
    i += 1
    print()


"""print * in (5,10) rectangle form"""

for i in range(5):
    for j in range(10):
        print('*', end = ' ')
    print()


"""Print borders of (5,10) rectangle using for and while loop""" 

for i in range(5):
    for j in range(10):
        if i == 0 or i == 5-1 or j == 0 or j == 10-1:
            print('*', end = ' ')
        else:
            print(' ', end = ' ')
    print()


i = 0
while i < 5:
    j = 0
    while j < 10:
        if i == 0 or i == 5 - 1 or j == 0 or j == 10 - 1:
            print("*", end = " ")
        else:
            print(" ", end = " ")
        j += 1
    i += 1
    print()


"""
*
* *
* * *
* * * *
* * * * *
"""
row = 5
for i in range(1, 6):
    for j in range(1,i+1):
        print('*', end = ' ')
    print()


"""
* * * * *
* * * *
* * *
* *
*
"""
for i in range(5,0,-1):
    for j in range(i,0,-1):
        print('*', end = ' ')
    print()


"""
1
1 2
1 2 3
1 2 3 4
1 2 3 4 5
"""
for i in range(1,6):
    for j in range(1,i+1):
        print(j, end = ' ')
    print()


"""
5 4 3 2 1
4 3 2 1
3 2 1
2 1
1
"""
for i in range(5,0,-1):
    for j in range(i,0,-1):
        print(j, end = ' ')
    print()


"""
    *
   * *
  * * *
 * * * *
* * * * *
"""
# row  = 5
# space and * both are changing
# space is decreasing and * is increasing

for i in range(5):
    for j in range(5-i-1):
        print(" ", end = "")
    for k in range(i+1):
        print("*", end = " ")
    print()

# OR

for i in range(1, 6):
    for j in range(5-i):
        print(" ", end = "")
    for k in range(i):
        print("*", end = " ")
    print()


"""
    *
   ***
  *****
 *******
*********
"""
for i in range(5):
    for j in range(5-i-1):
        print(" ", end = "")
    for k in range(2*i+1):
        print("*", end = "")
    print()


"""
        *
      * * *
    * * * * *
  * * * * * * *
* * * * * * * * *
Using for and while loop.
"""
for i in range(5):
    for j in range(5-i-1):
        print(" ", end = " ")
    for k in range(2*i+1):
        print("*", end = " ")
    print()


i = 1
while i <= 5:
    # Print spaces
    j = 1
    while j <= 5 - i:
        print(" ", end=" ")
        j += 1

    # Print stars
    k = 1
    while k <= (2 * i - 1):
        print("*", end=" ")
        k += 1

    print()
    i += 1


"""print * in reverse pyramid form"""

i = 5
while i >= 1:
    j = 1
    while j <= 5-i:
        print(" ", end = " ")
        j+=1
    k = 1
    while k <= (2*i - 1):
        print("*", end = " ")


        k += 1
    i -= 1
    print()

