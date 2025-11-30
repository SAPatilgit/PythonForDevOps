import subprocess
import os
import json
from datetime import datetime


def cmd_run(cmd):
    result=subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode !=0:
        raise Exception(f"invalid command: {result.stderr}")
    return result.stdout.strip()
 

def cpu_usage():
    output= cmd_run("top -bn1 | grep 'Cpu(s)'" )
    usage= 100 - float(output.split(",")[-4].split("%")[0])
    return round(usage,2)

def mem_usage():
    output= cmd_run("free -m|grep mem:")
    parts=output.split()
    total=int(parts[1])
    used=int(parts[2])
    usage=(used/total) *100
    return round(usage, 2)

def check_status(value, warn=60, crit=80):
    if value >=crit:
        return  "CRITICAL"
    elif value >=warn:
        return "WARNING"
    return "ok"

if __name__ == "__main__":
    cpu=cpu_usage()
    mem=mem_usage()

    status={
        "timestamp": datetime.now().isoformat(),
        "cpu_usage":cpu,
        "cpu_status":check_status(cpu),
        "mem_usage":mem,
        "mem_status":check_status(mem)
        }

with open("system_health.json", "w") as f:
    json.dump(status, f, indent=4)
print(json.dumps(status, indent=4))


