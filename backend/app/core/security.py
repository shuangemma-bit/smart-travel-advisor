from pwdlib import PasswordHash
from pwdlib.exceptions import PwdlibError

password_hash = PasswordHash.recommended()

def hash_password(password:str):

    return password_hash.hash(password)

def verify_password(password: str, hashed:str):
    try:
        return password_hash.verify(password,hashed)

    except PwdlibError:
        return False