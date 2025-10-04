#Функція шифрування
def encrypt_message(s, N):
    encrypted = ""
    for ch in s:
        encrypted += chr(ord(ch) + N)
    return encrypted

#Функція дешифрування
def decrypt_message(s, N):
    decrypted = ""
    for ch in s:
        decrypted += chr(ord(ch) - N)
    return decrypted