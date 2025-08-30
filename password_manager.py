# the goal is to organize and store all the passwords along with the username or the account
# they´re associated within a text file. We´re not going to store the passwords in plain text,
# we´re going to encrypt the passwords (so there´s going to be a "master" password)

# write passwords and usernames paired
# place the in the text file
# add the password to access this file

import os

print("Welcome to your password manager")

website = input("Type the website name where you have signed up: ")
username = input("Type your chosen username: ")
password = input("Type the selected password: ")

print("File will be created in:", os.getcwd())

# Create (or overwrite) a text file
with open("password_manager.txt", "w") as file:
    file.write(f"Website: {website}\n")
    file.write(f"Username: {username}\n")
    file.write(f"Password: {password}\n")
