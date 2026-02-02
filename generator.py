import random
letters="abcdefghijklmnoprstvwxyzABCDEFGHIJKLMNOPRSTVWXYZ"
digits="1234567890"
symbols="!@#$%&*?"
all_chars=letters + digits + symbols
def read_password(min_len=4,max_len=128):
    while True:
        raw=input("Enter the length of your password:")
        try:
            length=int(raw)
        except ValueError:
            print("Invalid output!")
            continue

        if length<min_len:
            print("Password is not long enough")
            continue
        if length>max_len:
            print("Password is way too long")
            continue
        return length
        
def generate_password(length):
    password_chars=[]
    for i in range(length):
        password_chars.append(random.choice(all_chars))
    return "".join(password_chars)
def main():
    length = read_password()
    password = generate_password(length)
    print("Generated password:", password)
main()
    
