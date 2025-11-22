
##and keuword
username="sangram"
password="admin@123"

if username =="sangram" and password=="admin@123":
    print("Login successful")
else:
    print("Invalid creds")

## Or


role= "developer"
department = "devops"

if role == "developer" or department=="developer":
    print("you have privilled access to deployment pipeline")
else:
    print("please check with admin")

##not

is_server_up= False
if not is_server_up:
    print("Alert ! server is down")

##if

replica = 4
if replica < 5:
    print("warning , pods are not fully up ")


##else
cpu = 60
if cpu >= 88:
    print("cpu is utilizing half of space")
else:
    print("cpu is in good state")

##elif

status_code=200

if status_code==200:
    print("health pass")
elif status_code==400:
    print("svc is not healthy")
elif status_code==503:
    print("server not found")
else:
    print("please check the url")


##while

attempt=1

while attempt <=3:
    print(f"trying to connect to database...attempt {attempt}")
    attempt +=1
print("limit reach")


##for loop

servers =["dev","sit","preprod","prod"]

for  server in servers:
    print(f"pinging server:",servers)

##in
env= "bat"
if env in servers:
    print("server found.. ssh to server")
else:
    print("server not found")

##

try:
    number = int("abc")
    print("converted successfully")
except ValueError:
    print("error")

try:
    f=open("kewords.md")
    print("file opned")
except FileNotFoundError:
    print("file missing")
finally:
    print("attemp completed")

##return

def check_disk_usage(usage):
    if usage >80:
        print("disk space low")
    else:
        print("disk space ok")
check_disk_usage(70)

def total_cost(qty, price):
    return qty * price
bill= total_cost(5,10)
print("total bill", bill)
    

##class
class server:
    def __init__(self, hostname, ip, enviroment):
        self.hostname  = hostname
        self.ip = ip
        self.enviroment = enviroment
    def show_details(self):
        print(f"server: {self.hostname}, IP:{self.ip}, env: {self.enviroment}")
server1 = server("bau01","10.135.0.150","prod")
server1.show_details

##with
with open("optput.log","w") as file:
    file.write("service started successfullly")
