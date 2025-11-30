# check if a container is running
import subprocess

def cmd_run(cmd):
    """
    run shell command and return clean output
    """
    output= subprocess.run(cmd , capture_output=True, text=True, shell=True)
    if output.returncode !=0:
        raise Exception (f"invalid command: {output.stderr}")
    return output.stdout.strip()

def container_status(container):
    output=cmd_run(f"docker ps -a --filter 'name={container}' --format '{{{{.Status}}}}'")
    
    if output == "":
        return "not found"
    if "UP" in output:
        return "Running"
    return "Stopped"

if __name__=="__main__":
    container = "foundation"

    status = container_status(container) 

    print (f"container: {container}")
    print (f"status: {status}")