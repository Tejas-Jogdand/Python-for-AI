import torch

# 0D tensor
a = torch.tensor(10)

# 1D tensor
b = torch.tensor([10, 20, 30])

# 2D tensor
c = torch.tensor([
    [1, 2],
    [3, 4]
])

print(a)
print(b)
print(c)

print()

print(a.shape)
print(b.shape)
print(c.shape)