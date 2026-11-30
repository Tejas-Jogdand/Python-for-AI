# Mode	Purpose
# r	Read
# w	Write (overwrites existing content)
# a	Append
# x	Create a new file; error if it exists
# r+	Read and write


file = open("notes.txt","w")

file.write("Learning Python for GenAI")
file.write("\nLearning Agentic AI")

# file_content = file.read()
# print(file_content)

file.close()