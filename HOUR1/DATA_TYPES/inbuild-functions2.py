import re

arn = "arn:aws:iam:123456789:user/sangram password"
provider = "AMAZON WEB services"
image="foundation:v17.1_dev1"
env=["dev","sit","preprod","prod"]
instruction="This is an insurance based product dploying using microservice via DOCKER , jenkins, kubernetese containers"
service_name="foundation-app"

container = service_name +" "+image
print(container)

lenth=len(arn)
print(lenth)

tool= instruction.split()[10].lower()
print(tool)

run = tool +"run -d" + container
print(run)

substring = "DOCKER"
if substring in instruction:
    print("tool found :", substring)

platform = r"This"

engine = re.match(platform, instruction)
if engine:
        print("engine found:", engine.group())
else:
        print("no engine found")

replace=re.sub(platform, substring, instruction)
print(replace)




text = "apple,banana,orange,grape"
pattern = r"," 

split_result = re.split(pattern, text)
print("Split result:", split_result)



