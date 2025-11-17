print("diamond generator!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")

r=int(input("enter number of rows: "))
if r%2==0:
    hr=int(r/2)
else:
    hr=int(r/2)+1
space=hr-1

for i in range(1,hr+1):
    for j in range(1,space+1):
        print(end=" ")
    space=space-1
    num=1
    for j in range(2*i-1):
        print(end=str(num))
        num+=1
    print()
space=1

for i in range(1,hr):
    for j in range(1,space+1):
        print(end=" ")
    space+=1
    num=1
    for j in range(1,2*(hr-i)):
        print(end=str(num))
        num=num+1
    print()
