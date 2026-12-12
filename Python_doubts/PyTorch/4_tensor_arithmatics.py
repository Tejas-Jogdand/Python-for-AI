import torch

a = torch.tensor([10, 20, 30])
b = torch.tensor([1, 2, 3])

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a @ b)   #Matrix multiplication.


print()


x = torch.tensor([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(x[0])       # First row
print(x[:, 0])    # First column
print(x[1, 2])    # Second row, third column


print()


x1 = torch.tensor([1, 2, 3, 4, 5, 6])

print(x1.shape)
y = x1.reshape(2, 3)
print(x1)

x2 = torch.tensor([1, 2, 3, 4, 5, 6])
y = x2.reshape(2, -1)     #-1 tells PyTorch to automatically calculate that dimension.

#.reshape(-1) or .flatten() to convert tensor in 1D

print()


input_ids = torch.tensor([101, 205, 309, 410])         #torch.Size([4]) 
input_ids = input_ids.unsqueeze(0)          #becuase LLM models commonly expect a batch dimension too.

print(input_ids)
print(input_ids.shape)