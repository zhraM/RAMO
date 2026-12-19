import random
assis_name = "RAMO PERSONAL ASSISTANT"
version = "0.1.0"
status = "Online"
print(f"{assis_name}\nVersion : {version}\nStatus : {status}")
print("------------------")
hello = "Hello! I'm RAMO. \nWhat should I call you? "
user_name = input(hello)
welcome = [f"Nice to meet you, {user_name}.", f"I'm glad you're here{user_name}.", f"Welcome back,{user_name}!"]
print(random.choice(welcome))