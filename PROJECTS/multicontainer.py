## for multiple cotainers are in running state
import subprocess

def cmd_run(cmd):
    result = subprocess.run(cmd , capture_output=True, shell=True , text=True)
    if result.returncode != 0:
        raise Exception(f"invalid command found: {result.stderr}")
    return result.stdout.strip()

def containers_List():
    output = cmd_run("docker ps -a --format '{{.Names}}'")
    return output.split("\n") if output else []


def container_status(containers_name):
    output= cmd_run(f"docker ps -a --format 'Name={containers_name}' --format '{{{{.Status}}}}'")

    if output == "":
        return "NOT FOUND"
    if "UP" in output:
        return "Running"
    return "Exited"

if __name__ == "__main__":
    containers= containers_List()

    if not containers:
        print("No containers found!")
        exit()
    
    exited_list = []

    for container in containers:
        status = container_status(container)
        print(f"{container} --> {status}")

        if status != "RUNNING":
            exited_list.append((container, status))

    print("\n----- Exited / stopped Conatiner -------")
    
    if exited_list:
        for name, status in exited_list:
            print(f"{name} --> {state}")
    else:
        print("All containers are running!")



if __name__=="__main__":
    containers= containers_List()

    if not containers:
        print("No container Found")
        exit()

    exited_list=[]

    for container in containers:

        status= container_status(container)
        print (f"{container}-->{status}")

        if status != "RUNNING":
            exited_list.append((container, status))
            


