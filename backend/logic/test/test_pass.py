import sys
import os

# add path of password module to sys-path
module_path = os.path.abspath(os.path.join('..', 'password'))  
sys.path.append(module_path)

from password import hash_pwd, check_pwd

password_input = input("Geben Sie Ihr Passwort ein: ")

# create hashed password
h_pwd = hash_pwd(password_input)
print(h_pwd)

wrong_password = 'WrongPassword'

# check if the passwords same or not
print(check_pwd(h_pwd, password_input))
print(check_pwd(h_pwd, wrong_password))