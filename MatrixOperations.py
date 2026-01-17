import numpy as np
# matrix input
def inputMatrix(name):
    r = int(input(f"Enter rows of {name}: "))
    c = int(input(f"Enter columns of {name}: "))
    print(f"Enter elements of {name} (row-wise): ")
    data = []
    for i in range(r):
        row = list(map(float, input().split()))
        # the above line converts string numbers into real numbers and then stores them into a list
        data.append(row) # appends the inputs of row into data
    return np.array(data) # makes data as numpy array
P = inputMatrix("Matrix P")
print("-------------------------------------------------------------------")
print("Let's do Matrix Operations!")
while True:
    print("\n1. Addition\n2. Subtraction\n3. Multiplication")
    print("4. Transpose\n5. Determinant\n6. Inverse")
    print("7. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        print("\n--------------------")
        Q = inputMatrix("Matrix Q")
        if P.shape == Q.shape:
            print("Result:\n",P+Q)
        else:
            print("Matrices should be of same order!")
        print("--------------------")
    elif choice == 2:
        print("\n--------------------")
        Q = inputMatrix("Matrix Q")
        if P.shape == Q.shape:
            print("Result:\n",P-Q)
        else:
            print("Matrices should be of same order!")
        print("--------------------")
    elif choice == 3:
        print("\n--------------------")
        Q = inputMatrix("Matrix Q")
        if P.shape[1] == Q.shape[0]:
            print("Result:\n",P@Q)
        else:
            print("Column of first matrix should match row of second matrix!")
        print("--------------------")
    elif choice == 4:
        print("\n--------------------")
        print("Transpose:\n",P.T)
        print("--------------------")
    elif choice == 5:
        print("\n--------------------")
        if P.shape[0] == P.shape[1]:
            print("Determinant: ",round(np.linalg.det(P),2))
            # sometimes due to error of floating point, a very small insignificant amount
            # of decimal gets added. To reduce this error, we round off to 2 places here.
        else:
            print("Matrix is not a square matrix!")
        print("--------------------")
    elif choice == 6:
        print("\n--------------------")
        if P.shape[0] == P.shape[1]:
            if not np.isclose(np.linalg.det(P),0): # this returns True if determinant is very close to 0
                print("Inverse:\n",np.linalg.inv(P))
            else:
                print("Inverse not possible!")
        else:
            print("Inverse possible only for square matrix!")
        print("--------------------")
    elif choice == 7:
        print("Hope you found the answers! BYE-BYE")
        break
    else:
        print("Invalid Choice!")
print("-------------------------------------------------------------------")