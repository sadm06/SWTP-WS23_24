from werkzeug.security import generate_password_hash, check_password_hash

# generate sha-256 hashed password and return it
def hash_pwd(pwd):
    hashed_pwd = generate_password_hash(password=pwd)
    return hashed_pwd

# check if the hashed password same with password in clear text
def check_pwd(hashed_pwd, pwd):
    if check_password_hash(hashed_pwd,pwd):
        return True
    else:
        return False




