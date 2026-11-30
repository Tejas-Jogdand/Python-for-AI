#Nested Dictionaries

user = {
    "name": "Tejas",
    "skills": ["JavaScript", "React", "Python"],
    "profile": {
        "experience": "Web Development",
        "learning": "Generative AI"
    }
}

print(user["skills"][0])
print(user["profile"]["learning"])


# AI application perspective

# message = {
#     "role": "user",
#     "content": "Explain how RAG works",
#     "metadata": {
#         "timestamp": "2026-11-28",
#         "source": "web"
#     }
# }