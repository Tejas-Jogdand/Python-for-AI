import torch

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

x = torch.tensor([
    [1, 2],
    [3, 4]
])

print("Original device:", x.device)

x = x.to(device)

print("New device:", x.device)
print("Shape:", x.shape)