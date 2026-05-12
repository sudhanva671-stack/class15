def add(P,Q):
    return P + Q

def sub(P,Q):
    return P - Q

def mul(P,Q):
    return P * Q

def div(P,Q):
    return P / Q

print("enter the choice:")
print("a.Addition")
print("b.subtraction")
print("c.Multiplication")
print("d.division")

choice=input("Enter the choice (a/b/c/d):")
if choice=="a" or choice=="b" or choice=="c" or choice=="d":
    num_1=int(input("Enter the number:"))
    num_2=int(input("enter the number:"))

    if choice=='a':
        print(num_1, "+" ,num_2, "=",add(num_1,num_2))
    elif choice=='b':
        print(num_1, "-" ,num_2, "=",sub(num_1,num_2))
    elif choice=='c':
        print(num_1, "*" ,num_2, "=",mul(num_1,num_2))
    elif choice=='d':
        print(num_1, "/" ,num_2, "=",div(num_1,num_2))
else:
    print("invalid choice")




        


