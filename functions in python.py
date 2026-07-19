'''a=10
b=20
print("sum:",a+b)
print("diff:",a-b)
print("mul:",a*b)
a=100
b=200
print("sum:",a+b)
print("diff:",a-b)
print("mul:",a*b)
a=1000
b=2000
print("sum:",a+b)
print("diff:",a-b)
print("mul:",a*b)'''


#USING FUNCTIONS
'''def calculate(a,b):
    print("sum:",a+b)
    print("diff:",a-b)
    print("mul:",a*b)
calculate(10,20)
calculate(100,200)
calculate(1000,2000)'''

'''def calculate(a,b):
    print("sum:",a/b)
    print("diff:",a//b)
    print("mul:",a%b)
calculate(10,20)
calculate(100,200)
calculate(1000,2000)'''


'''def add():
    a=int(input("a value"))
    b=int(input("b value"))
    print(a+b)
add()'''

'''def add():
    a=int(input("a value"))
    b=int(input("b value"))
    print(a+b)
    add()
add()'''


'''def fullname():
    fname=input("enter the first name:")
    lname=input("enter the last name:")
    print((fname+" "+lname).title())
fullname()'''

'''def add():
    a=int(input("a value"))
    b=int(input("b value"))
    c=int(input("enter the option 1 or 2 or 3"))
    if c==1:
        print("add:",a+b)
    elif c==2:
        print("sub:",a-b)
    elif c==3:
        print("mul:",a*b)
    add()
add()'''

'''def hi():
    a=int(input("enter the total number of workers:"))
    b=int(input("enter the amount:"))
    c=b/a
    print(c)
hi()'''

'''def hi():
    a=int(input("enter the total number of workers:"))
    b=int(input("enter the amount:"))
    c=b/a
    print(f"amount{c}")
hi()'''

'''def hi():
    a=int(input("enter the total number of workers:"))
    b=int(input("enter the amount:"))
    c=b/a
    print("amount{}".format(c))
hi()'''

'''while True:
    def sum:
        a=int(input("enter a value"))
        b=int(input("enter b value"))
        n=int(input("enter the option:"
                    1.add
                    2.sub
                    3.mul))
        if n==1:
            print(a+b)
        else:
            print(a-b)
        else'''
#print vs return
#print/return
'''def add(a,b):
    print(a+b)
add(4,5)
def add(a,b):
    return a+b
print(add(2,3))
def add(a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
add(2,3)

def add(a,b):
    c=a+b
    d=a-b
    e=a*b
    return (c)
    return (d)
    return(e)
print(add(2,3))'''

'''def add(a,b):
    c=a+b
    d=a-b
    e=a*b
    #return (c)
    #return (d)
    #return (e)
    return (c,d,e)
print(add(2,3))'''
#keywords and positional arguments
'''def details(id,name,mail):
    id=10
    name="Rupesh"
    mail="pillirupesh999@gmail"
    print(id,name,mail)
details(id="id",name="name",mail="mail")'''

'''def details(id,name,mailid):
    print(id,name,mailid)
details(id="id",name="name",mailid="mailid")
details(id="10",name="a",mailid="a@gmail.com")
details(id="20",name="b",mailid="b@gmail.com")
details("30","c","c@gamil.com")
details("d@gmail.com","d","40")
details(name="e",id="50",mailid="e@gmail.com")
details(name="10",id="f@gmail.com",mailid="f")'''

'''a=10
b=20
a,b=b,a
print("a value is:",a)
print("b value is:",b)'''

'''a=10
b=20
temp=a
a=b
b=temp
print("a value",a)
print("b value",b)'''
'''a=10
b=20
a=a+b
b=a-b
a=a-b
print("a value",a)
print("b value",b)'''

'''def grocery(item,price):
    print("item is %s",item)
    print("price is %d",price)
grocery("thumsup",50)'''
'''def grocery(item="thumsup",price=100):
    print("item is %s",item)
    print("price is %d",price)
grocery()'''
'''def grocery(item,price=100):
    print("item is %s",item)
    print("price is %d",price)
grocery("thumsup")'''
def grocery(item="thumsup",price):#non def arg follows def arg
    print("item is %s",item)
    print("price is %d",price)
grocery(100)







                  
