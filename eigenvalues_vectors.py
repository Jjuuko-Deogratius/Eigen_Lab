import numpy as np
B = np.array([[3,1],
              [0,2]])
eigenvalues, eigenvectors = np.linalg.eig(B)

print('Matrix B:')
print(B)
print("EIgen Values:")
print(eigenvalues)
print('\n Eigen Vector:')
print(eigenvectors)

# Eigen values of Matrix B =  λ=3,  λ=2
# Eigen Vectors: for  λ=3, v1 = 1,0
#                for  λ=2, v2 = -.007,0.707