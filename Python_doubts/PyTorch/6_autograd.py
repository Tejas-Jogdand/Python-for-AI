# model.eval()

# inputs = inputs.to(model.device)      #Moves input to cpu/gpu where model is loaded

# with torch.inference_mode():
#     output = model.generate(inputs)


# Method	                               Purpose
# model.eval()	              Changes model behaviour to evaluation mode
# torch.no_grad()	          Disables gradient tracking
# torch.inference_mode()	  Disables gradient tracking with additional inference optimizations