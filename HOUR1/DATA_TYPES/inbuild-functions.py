arn = "arn:aws:iam:123456789:user/sangram password"
provider = "AMAZON WEB services"
image="foundation:v17.1_dev1"
print(arn.split("/") [1])

name = arn.split("/") [1]
id = arn.split(":")[3]

print(id)
print(name.upper())

user = name + " " + id
print(user)

length= len(arn)
print(length)

print("length of arn", length)

specprovider= provider.split()[1].lower()
print(specprovider)

provider_new= provider.replace("AMAZON","AWS")
print(provider_new)

print(image.split(":"))

stripped_provider= provider.strip()
print(stripped_provider)

text = "   Some spaces around   "
stripped_text = text.strip()
print("Stripped text:", stripped_text)
print(text)

find_pass = "password"
if find_pass in arn:
    print(find_pass,"found in file")

text = "Python is awesome"
substring = "is"
if substring in text:
    print(substring, "found in the text")

basic_pay= 100
variable_pay=50.23425

total_salary= basic_pay + variable_pay
print(total_salary)
roundfig= round(total_salary, 2)
print(roundfig)

result3 = abs(-7)
print("Absolute Value:", result3)


