#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)
if number >= 0:
    lstdig = number % 10
else:
    lstdig = -1*(10 - number % 10)
print("Last digit of", number, "is", lstdig, end=" ")
if lstdig > 5:
    print("and is greater than 5")
if lstdig < 6 and number != 0:
    print("and is less than 6 and not 0")
if lstdig == 0:
    print("and is 0")
