def Karatsuba(x,y):
    if x < 10 or y < 10:
        return x * y
    n = max(len(str(x)), len(str(y)))
    m = n // 2
    high_x, low_x = divmod(x, 10**m)
    high_y, low_y = divmod(y, 10**m)
    a = Karatsuba(high_x, high_y)
    b = Karatsuba(low_x, low_y)
    c = Karatsuba(high_x + low_x, high_y + low_y)
    return a*10**(2*m) + (c-a-b)*10**m + b
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
print(f"Result: {Karatsuba(a,b)}")