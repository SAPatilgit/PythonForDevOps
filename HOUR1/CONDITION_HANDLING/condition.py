import sys

type = sys.argv[1]


if type== "t2.micro":
    print("okay, this will charge you 2 dollar per day")
elif type == "t2.medium":
    print("this will charge you 5 dollar per day")
elif type == "t5.xlarge":
    print("this will charge you 10 dollar per day ")
else:
    print("please select valid instance")