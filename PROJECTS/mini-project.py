## server health monitoring tool

import time
from _datetime import datetime as dt

##env variable

log_file="server_log.txt"

## Class defination

class server:
    def __init__(self, name, ip, env, status=True):
        self.name = name
        self.ip = ip
        self.env = env
        self.status = status
    
    def check_health(self):
        """
        Simulate server health check
        """
        return self.status
    
    def show_details(self):
        print(f"server: {self.name}, ip: {self.ip}, env:{self.env} ")

## Logging function

def write_log(message):
    current_time= dt.now().srtftime("%y-%m-%d %H:%M:%S")
    log_entry= f"[{current_time}]{message}\n"

    with open(log_file  , "a") as f:
        f.write(log_entry)


def monitor_sever(servers):
    for server in servers:

        print(f"\ncheking server: {server.name},{server.ip}")
        write_log(f"started health check for{server.name}")

        attempt = 1

        while attempt <= 3:
            try:
                if server.check_health():
                    print("server is up")
                    write_log(f"{server.name} is Up")
                    break
                else:
                    raise Exception("server unreachable")
            except Exception as e:
                print(f"attempt {attempt}:{e}")
                write_log(f"{server.name}:attempt {attempt} failed")
                time.sleep(1)
                attempt +=1
            finally:
                print("attemp completed")


