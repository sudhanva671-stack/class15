def interestpay(P,T,R):
    return P*T*R/100
p=int(input("enter the principal amt:"))
t=int(input("enter the time"))
r=int(input("enter the rate:"))

print("rate of interest is:",interestpay(p,t,r))
    