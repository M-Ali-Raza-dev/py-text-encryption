import sys, base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

SALT = b'static-demo-salt-change-me'

def key_from(password):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=SALT, iterations=200_000)
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

def encrypt(path, password):
    f = Fernet(key_from(password))
    data = open(path, 'rb').read()
    open(path + '.enc', 'wb').write(f.encrypt(data))
    print(f"Encrypted -> {path}.enc")

def decrypt(path, password):
    f = Fernet(key_from(password))
    out = path[:-4] if path.endswith('.enc') else path + '.dec'
    open(out, 'wb').write(f.decrypt(open(path, 'rb').read()))
    print(f"Decrypted -> {out}")

if __name__ == '__main__':
    if len(sys.argv) != 4:
        print("Usage: python main.py encrypt|decrypt <file> <password>"); sys.exit(1)
    cmd, path, pw = sys.argv[1:]
    (encrypt if cmd == 'encrypt' else decrypt)(path, pw)