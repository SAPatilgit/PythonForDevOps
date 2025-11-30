## check cpu memory and disk

import subprocess


def cmd_run(cmd):
    result= subprocess.run(cmd, capture_output=True, shell=True, text=True)
    if result.returncode !=0:
        raise Exception(f"Invalid command")
    return result.stdout.strip()

def cpu_check():
    output = cmd_run("top -bn1| grep 'Cpu(s)'")
    cpu_usage = float(output.split(",")[-4].split("%")[0])
    return round(100 - cpu_usage, 2)

def mem_check():
    output = cmd_run("free -m| grep Mem:")
    mem_usage = output.split()
    total = float(mem_usage[1])
    used = float(mem_usage[2])
    return round((total - used)*100, 2)

def disk_check():
    output = cmd_run("df -h / | tail -1")
    capacity = output.split()[4]
    return float(capacity.replace ("%" , ""))

##main block

if __name__ == "__main__":
    cpu= cpu_check()
    mem= mem_check()
    disk = disk_check()

print(f"cpu check: {cpu}%")
print(f"(cpu check: {mem}%")
print(f"disk check: {disk}%")
