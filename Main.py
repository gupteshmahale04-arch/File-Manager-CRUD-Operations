# project - CRUD Operation
#C:\Users\guptesh\OneDrive\Desktop\File_H

from pathlib import Path  # for the find the file libreary 
import os
def readfileandfolder(): # function 
    p=Path('')
    items=list(p.rglob('*'))
    for index,file in enumerate(items):
        print(f"{index+1} - {file}")



def create_file():
    readfileandfolder()
    try:
        file_name =input(" Enter name of your file :")
        p=Path(file_name)
        if p.exists():
            print("FILE ALREADY EXISTS ")
        else:
            with open(file_name,'w') as file :
                content=input('Enter your file content:')
                file.write(content)
                print('FILE ADDED!')

    except Exception as e :
        print(e)


def read_file():
    try:
        readfileandfolder()
        file_name=input('Enter name of your file : ')
        p=Path(file_name)
        if p.exists():
            with open(file_name,"r") as file  :
                print(file.read())
        else:
            print("FILE NOT FOUND!")
 
    except Exception as e :
        print(e)




def Updat_file():
    try:
        readfileandfolder()
        file_name=input('Enter name of your file :')
        p=Path(file_name)
        if p.exists():
            print('Press 1 to Overwrite the contend')
            print('Press 2 to append New  contend')
            
            option=int(input('Enter your choice for updating a file:'))
            if option==1:
                with open(file_name,'w')as file:
                    content =input('Enter your Content:')
                    file.write(content)
                    print("Content Changed.....")
            

            elif option==2:
                with open(file_name,'a')as file:
                    content =input('Enter your Content:')
                    file.write(content)
                    print("Content Changed.....")
                
            else:
                print("Invelid Input")
        else:
            print("file does not exists !")

    except Exception as e :
        print(e)



def Delet_file():
    try :
        readfileandfolder()
        file_name=input('Enter name of your file :')
        p=Path(file_name)
        if p.exists():
             
            os.remove(p)   #os is removing path of that file completly from os
                   
            print("File  Deleted ")

        else:
            print("File  not Exist")


    except Exception as e :
        print(e)       

        
while True:
    print("Press 1 for Creating File")
    print("Press 2 for Reading File")
    print("Press 3 for Updating File")
    print("Press 4 for Deleting File")
    print("Press 0 for Exiting.......")

    option=int(input("Enter your choice :"))

    if option==1:
        create_file()
    if option==2:
        read_file()
    if option==3:
        Updat_file()
    if option==4:
        Delet_file()
    if option==0:
             break 

