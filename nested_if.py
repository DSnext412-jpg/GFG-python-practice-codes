x=int(input("enter 0 for quite"))
while x!=0:
    age=int(input("enter age: "))
    havecard=True

    if age>=18:
        if havecard==True:
            print('you can vote')
            

    if age<18:
        print("you can't vote")
    
    del(x)
    x=int(input("enter 0 for quite"))
