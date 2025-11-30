import os

def filesList (folder):
    try:
        files = os.listdir(folder)
        return files , None
    except FileNotFoundError:
        return None, "folder not found"
    except PermissionError:
        return None, "permission denied"

def main():

    folders= input("please enter folders name:").split()

    for folder in folders:
        files , error = filesList(folder)
        if files:
            print(f" Files in {folder}")
            for file in files:
                print(file)
    else:
        print(f"Error in {folder}:{error}")

if __name__=="__main__":
    main()