
##identify the module  os module can talk operating system

import os
##read  input from users and convert into list so we can easily use it 
folders = input("Please provide the list of folers name with spaces in between: ").split()
print(folders)
## read all folder so use for 
for folder in folders:
##now list the directory from selected folder
    try:
        files = os.listdir(folder)
    except FileNotFoundError:
        print(f"please provide the valid folder name, {folder} does not exit ")
        break
    except PermissionError:
        break

    
    print("listing files for the folder:"+ folder)
    print(files)

    for file in files:
        print(file)




