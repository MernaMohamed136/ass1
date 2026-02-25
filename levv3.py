import numpy as np
def tanh(x):
    return np.tanh(x)
np.random.seed(42)
x = np.array([[0.6],
              [0.9]])  
W1 = np.random.uniform(-0.5, 0.5, (2, 2))  
W2 = np.random.uniform(-0.5, 0.5, (1, 2))   
b1 = np.array([[0.5],
               [0.7]])  
b2 = np.array([[0.5]])
z1 = np.dot(W1, x) + b1
a1 = tanh(z1)
z2 = np.dot(W2, a1) + b2
output = tanh(z2)
print("Network Output:")
print(output)