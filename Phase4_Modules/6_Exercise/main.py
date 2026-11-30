# Exercise 3 — Environment variables

# Install python-dotenv, create a .env containing APP_NAME=MyAssistant,
# and retrieve it using os.getenv().Hint: Use load_dotenv() before calling os.getenv().

import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME=os.getenv("APP_NAME")
print(APP_NAME)