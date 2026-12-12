import torch

x = torch.tensor([
    [1, 2, 3],
    [4, 5, 6]
])

print(x.shape) #Dimensions of tensor
print(x.ndim)  #Number of dimensions
print(x.dtype)  #Data type of elements
print(x.size())  #Returns tensor shape
print(x[0,2])