import secrets
import string


def make_password(length= 12):
    alphabet = string.ascii_letters + string.digits + "!@#$%"
    return "".join(secrets.choice(alphabet) for _ in range(length))

print(make_password(16))


    
    
    