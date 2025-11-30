import subprocess
from datetime import datetime

def cmd_run(cmd):
    result=subprocess.run(cmd, capture_output=True, shell=True, text=True)
    if result.returncode !=0:
        raise Exception("invalid argument")
    return result.stdout.strip()

def check_service(service_name):
    output=cmd_run(f"systemctl is-active {service_name}")
    if output == "active":
        return "RUNNING"
    elif output == "inactive":
        return "INACTIVE"
    elif output == "failed":
        return "FAILED"
    else:
        return "NOT FOUND"
    
def restart_service(service_name):
    output= cmd_run(f"systemctl restart {service_name}")
    return check_service(service_name)

def log(message):
    with open(f"output.log", "a") as file:
        file.write(f"{datetime.now().strftime("%y-%m-%d %H:%M:%S")}--> {message}\n")

if __name__=="__main__":
    services = ["nginx", "jenkins","httpd"]

    for service in services:
        status =check_service(service)
        print(f"{service}-->{status}")

        if status in ["INACTIVE","FAILED"]:
            print(f"Restarting {service}")
            log(f"{service} was {status} .restarting.")

            new_status=restart_service(service)
            print (new_status)

            log(f"{service} restared. Now status : {new_status}")

    