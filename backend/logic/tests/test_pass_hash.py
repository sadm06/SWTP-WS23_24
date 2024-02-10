# test script to check the password hash function
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path 
password_path = os.path.abspath(os.path.join(basedir,os.pardir, 'password'))
sys.path.append(password_path)

from pass_hash import hash_password

# input the password to be hashed
password_input = input("Geben Sie Ihr Passwort ein: ")

# call the function to hash the password and output the hashed value on the console
hash_password(password_input)
