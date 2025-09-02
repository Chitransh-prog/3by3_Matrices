import numpy as np

def transpose(m):
    t=m.copy()
    for i in range(3):
        for j in range(i+1, 3):
            t[i][j], t[j][i] = t[j][i], t[i][j]
    return t
    """return np.transpose(m)"""

def multiplication(m,m1):
    result = [[0]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            for k in range(3):
                result+=m[i][k]*m1[k][j]
    return np.array(result)
    """return np.dot(m,m1) Alternatively we can also use np.matmul(m,m1)"""

def determinant(m):
    """return np.linalg.det(m)
     Finding the determinant of a 3 by 3 matrix by Sarrus Method """
    positive_diagonal=(m[0][0]*m[1][1]*m[2][2])+(m[0][1]*m[1][2]*m[2][0])+(m[0][2]*m[1][0]*m[2][1])
    negative_diagonal=(m[2][0]*m[1][1]*m[0][2])+(m[2][1]*m[1][2]*m[0][0])+(m[2][2]*m[1][1]*m[0][1])
    det=positive_diagonal-negative_diagonal
    return det
    
#For Instance I have given 2 matrices which are 3x3 matrix
m=np.array([[8,7,9],
            [6,5,4],
            [3,2,1]])

m1=np.array([[1,2,3],
             [4,5,6],
             [7,8,9]])

while 1:
    print("Calculating Operations on 3x3 Matrix:-\n 1.Transpose\n 2.Multiplication\n 3.Determinant\n 4.Exiting...\n")
    choice=int(input("Enter your choice:-"))

    if (choice==1):
        print(transpose(m))
        
    elif (choice==2):
        print(multiplication(m,m1))
        
    elif (choice==3):
        print(determinant(m))

    elif (choice==4):
        print("Exiting...")
        break
    else:
        print("Invalid Choice")
