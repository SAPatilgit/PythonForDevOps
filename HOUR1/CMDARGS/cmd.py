import sys
import os
def add(num1 ,num2):
    total= num1 +num2
    return total

num1 = float(sys.argv[1])
operation = sys.argv[2]
num2 =float(sys.argv[3])


if operation == "add":
    output = add(num1, num2)
    print(output)



