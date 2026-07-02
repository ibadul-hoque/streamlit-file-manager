from pathlib import Path
import os
def createfile():
    try:
        name = input("enter the file name")
        path = Path(name)
        if not path.exists():
            with open (path,"w") as fs:
                data = input("what you want to write")
                fs.write(data)
            print ("file created successfully")
        else:
            print("sorry already file exists")
    except Exception as err:
        print(f"sorry an error has occured as {err}")

def readfile():
    try:
        name = input("tell me ur file name which yu want to read")
        path = Path(name)
        if path.exists():
            with open (path,"r") as fs:
                content = fs.read()
                print(f"your file content is \n {content}")
        else:
            print("your file doesn't exists")   
    except Exception as err:
        print(f"sorry an error has occured as {err}")

def updatefile():
    try:
        name = input("tell the file name you want to update")
        path = Path(name)
        if path.exists():
            print("1. renaming the file")
            print("2. Appending the content")
            print("3. Rewritting the content")

            choice = int(input("tell your new number file"))

            if choice == 1:
                newname = input("please enter the new name")
                new_path = Path(newname)
                if not new_path.exists():
                    path.rename(new_path)
                    print("newname is successfully done")
                else:
                    print("file already exists")

            elif choice == 2:
                with open (path,"a") as fs:
                    data = input("what do you want to append :-")
                    fs.write("\n" + data)
                print("succesfully appended your file")

            elif choice == 3:
                with open (path,"w") as fs:
                    data = input("what do you want to overwrite :-")
                    fs.write("\n" + data)
                print("succesfully overwritten")

    except Exception as err:
        print(f"sorry an error has occured as {err}")

def deletefile():
    try:
        name = input("tell the file name you want to update")
        path = Path(name)
        if path.exists():
            path.unlink()
            print("File successfully deleted")
        else:
            print("File doesn't exists")
    except Exception as err:
        print(f"An error has occured as {err}")


print("press 1 for creating a file")        
print("press 2 for reading a file") 
print("press 3 for updating a file") 
print("press 4 for deleting a file")

a = int(input("\n tell your resonse:-"))

if a == 1:
    createfile()

if a == 2:
    readfile()

if a == 3:
    updatefile()

if a == 4:
    deletefile()   