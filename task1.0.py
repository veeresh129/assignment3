input=int(input('Enter any number:'))
def factorial(n):
    if n<=1:
        return 1
    else:
        return n*factorial(n-1)
result = factorial(input)
print('the factorial number is:',result)


