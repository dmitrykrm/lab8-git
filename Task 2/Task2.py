from Functions import encrypt_message, decrypt_message
import os

#Очищення консолі
def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

#Меню програми
while True:
    print("1. Зашифрувати повідомлення")
    print("2. Розшифрувати повідомлення")
    print("\n0. Вийти\n")
    
    choice = input("Виберіть дію: ")
    clear_console()
    
    if choice == "1":
        text = input("Введіть повідомлення для шифрування: ")
        shift = int(input("Введіть величину зсуву N: "))
        encrypted = encrypt_message(text, shift)
        print(f"\nЗашифроване повідомлення: {encrypted}\n")

    elif choice == "2":
        text = input("Введіть зашифроване повідомлення: ")
        shift = int(input("Введіть величину зсуву N: "))
        decrypted = decrypt_message(text, shift)
        print(f"\nРозшифроване повідомлення: {decrypted}\n")

    else:
        print("Невірний вибір, спробуйте ще раз.")