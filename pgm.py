
n=int(input("enter the num of terms: "))
newlist=[]
even=[]
for i in range(n):
    b=int(input("enter num: "))
    newlist.append(b)
    if b%2==0:
     even.append(b)
print("the original list is: ",newlist)
print("the even list is: ",even)