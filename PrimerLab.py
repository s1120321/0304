'''
def isPrimer(n):
    for i in range( 2, n, 1):
        # print(i)
        if n%i == 0:
            #print(f"{n} is not a primer.")
            return False
        #break;
    else:
          #print(f"{n} is a primer.")
          return True
#
n = int(input("Input a number: "))
# print(n)
if isPrimer(n):
        print(f"{n} is a primer.")
else:
    print(f"{n} is not a primer.")
    
'''

def isPrimer(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False
    else:
        return True

for n in range(1, 101):
    if isPrimer(n):
        print(n)