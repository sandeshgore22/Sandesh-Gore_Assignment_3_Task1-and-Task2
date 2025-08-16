#Factorial
#0!=1
#1!=1*0! = 1*1 = 1
#2!=2*1! = 2*1 = 2
#3!=3*2! = 3*2 = 6
#4!=4*3! = 4*6 = 24
#5!=5*4! = 5*24 = 120
#6!=6*5! = 6*120 = 720

a=int(input('Enter a Number: '))

def factorial(a):
    if a < 2:
        return 1
    else:
        return a*(factorial(a-1))

result = factorial(a)

print('Factorial of',a,'is:',result)