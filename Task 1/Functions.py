#Видалення частини рядка між 1 і 3 цифрами
def rmbd(s):
    digit_indexes = [i for i, ch in enumerate(s) if ch.isdigit()]   #Індекси всіх цифр в рядку
    if len(digit_indexes) >= 3:             #Перевірка, чи є в рядку хоча б 3 цифри
        first = digit_indexes[0]            #Індекс 1 цифри
        third = digit_indexes[2]            #Індекс 3 цифри
        return s[:first] + s[third+1:]    #Повернення рядка з видаленою частиною між 1 і 3 цифрами
    else:
        return s                            #Якщо цифр менше 3, рядок лишається без змін