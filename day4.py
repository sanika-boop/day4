# print('sanikashirsat233'.isalnum())
# print('sanikashirsat'.isalpha())
# print('777f'.isdigit())
# print('sdsdsd'.islower())
# print(''.islower())
# print('SANIKAs'.isupper())
# print('My Name Is Sanika'.istitle())
# print(''.istitle())
# print(''.isspace())
# print("Hello".startswith("He"))
# print("hello".endswith("lo"))

# print("sanika".find("r"))
# print("Sanika".index("a"))
# print("sanika shirsat".count("s"))

# # # Check if a Key Exists in a dictionary
# data = {"name": "alice", "age": 30}
# if data.get("name") is not None:
#     print("Key exists")
# else:
#     print("Key does not exist")

# # count frequency of element in a list using dictoinary
#  input:data={1,2,2,3,4,3,5}
# outpu:{"1":1,"2":2,"3":2,"4":1,"5":1}
# list1 = [1,2,3,4,5]
# freq = {}
# for i in list1:
#     key = str(i)   # number la string madhe convert karto
#     freq[key] = freq.get(key, 0) + 1
# print(freq)

# # Exception Handling-------
# n1=int(input("Enter first value:"))
# n2=int(input("Enter second value:"))
# try:
#     print(n1/n2)
# except:
#     print("can't devide by zero")    
# print("To be continue")

# try:
#     n1=int(input("Enter first value:"))
#     n2=int(input("Enter second value:"))
#     print(n1/n2)
# except ZeroDivisionError:
#     print("can't devide by zero")
# except ValueError:
#     print("Enter only integer value:")
# print("To be continue")            

# # single except block
# try:
#     a=int(input("Enter first integer"))
#     b=int(input("Enter second integer"))
#     print(a/b)
# except(ValueError,ZeroDivisionError)as message:
#     print(message)    

# # default except block,
# try:
#    a=int(input("Enter first integer"))
#    b=int(input("Enter second integer"))
#    print(a/b)
# except(ValueError,ZeroDivisionError)as message:
#    print("Enter correct number:",message)
# except:
#    print("This is default part of except block")   

 
# try:
#    a=int(input("Enter first integer"))
#    b=int(input("Enter second integer"))
#    print(a/b)
# except(ValueError,ZeroDivisionError)as message:
#    print("Enter correct number:",message)
# else:
#    print("Everything is okay")

# try:
#    a=int(input("Enter first integer"))
#    b=int(input("Enter second integer"))
#    print(a/b)
# except(ValueError,ZeroDivisionError)as message:
#    print("Enter correct number:",message)
# finally:
#    print("I will allways executed")

# # nested try except block
# try:
#     a=int(input("Enter first value"))
#     b=int(input("Enter second value"))
#     try:
#         print(a/b)
#     except ZeroDivisionError as msg:
#         print(msg)
# except ValueError as msg:
#     print(msg)     

# try:
#     a=int(input("Enter first value"))
#     b=int(input("Enter second value"))
#     print(a/b)
# except(ZeroDivisionError,ValueError)as message:
#     print(message) 
# else:
#     print("there are no error in try block")
# finally:
#     print("i am finally block i always executed")    

# mylist=[5,7,8,3,7,8,9,2,3]
# newlist=[]
# for i in range(len(mylist)):
#     count=0
#     key=mylist[i]
#     j=i+1
#     while j<len(mylist):
#         if key == mylist[j]:
#             newlist.append(key)
#         j=j+1
# print(len(newlist))

# # find the second largest element
# list=[7,3,9,2,8]
# list.sort()
# print(list)
# print(list[-2])

# # while loop
# i=1
# while i<=5:
#     print(i)
#     i=i+1

# username=""
# password=""
# while username!="admin" or password !="admin":
#     username= input("Enter username:")
#     password= input("Enter password:")

# name="programming"
# vowels=['a','e','i','o','u']
# cons=0
# vowels=0
# for i in name:
#     if i in vowel:
#         vowel+=1
#     else:
#         cons+=1
# print("consonent=",cons)
# print("vowels=",vowels)

# # remove all occurrences of an element in a list
# list=[1,2,2,3,4,2]
# list=[x for x in list if x !=2]
# print(*list)

# calculate the product of list element

# f=open("myfile.txt","w")
# print("name of file:",f.name)
# print("file mode :",f.mode)
# print("readeble :",f.readable())
# print("writeable :",f.writable())
# print("file closed :",f.closed)
# f.close()
# print("file closed :",f.closed)

# # perform the write operation
# f=open("myfile.txt","a")
# f.write("\n Nagpur is a smart city")
# f.close()
# print("file operation is done")

# # insert the list
# f=open("myfile.txt","w")
# mylist=["sanika","pradip","shirsat"]
# mytuple=["\n sanikapradipshirsat"]
# f.writelines(mylist)
# f.writelines(mytuple)
# f.close()
# print("written work has done")

# # reading data from a file 
# f=open("myfile.txt","r")
# print(f.read())
# f.close()

# with open("myfile.txt","w")as f:
#     f.write("amit\n")
#     f.write("ashish\n")
#     f.write("prashant\n")
#     print("file closed:",f.closed)
# print("file closed:",f.closed)

# with open("myfile.txt","r")as f:
#     content=f.read()
#     print(content)

# f1=open("rcd.png","rb")
# f2=open("ai.png","wb")
# data=f1.read()
# f2.write(data)
# print("new image is available with name:")

# import csv
# f=open("student.csv","a",newline="")
# a=csv.writer(f)
# # a.writerow(["studentID","rollno","name","mobileno"])
# studentid=int(input("Enter student id:"))
# rollno=int(input("Enter your roll number:"))
# name=input("Enter your name:")
# mobileno=int(input("Enter your mobile no:"))
# a.writerow([studentid,rollno,name,mobileno])
# print("student record has save")

import csv
f=open("demo2.csv","a",newline="")
a=csv.writer(f)
# a.writerow(["rollno","name","mobileno","p1","p2","p3","total","percentage","email","result"])
rollno=int(input("Enter your rollno:"))
name=input("Enter your name:")
mobileno=int(input("Enter your mobileno:"))
p1=int(input("Enter your marks:"))
p2=int(input("Enter your marks:"))
p3=int(input("Enter your marks:"))
email=input("Enter your email:")
if p1<=40 or p2<=40 or p3<=40:
    result="pass"
else:
    result="fail"    
a.writerow([rollno,name,mobileno,p1,p2,p3,email])
print("student record has save")




