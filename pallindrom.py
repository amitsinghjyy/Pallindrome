print("please enter your string to check whether it is pallindrome or not :",end="")

s=input()
copy_s=""
l=len(s)
k=l-1

for i in range(0,l,1):
    copy_s+=s[k] #important this syntax work on string
    k-=1
 

if s==copy_s:
        print("your string is pallindrome.")
else:
        print("your string is not pallindrome.")
