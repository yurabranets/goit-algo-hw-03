#Щоб вивести список нормалізованих номерів треба ввести "exit"

import re

def normalize_phone(phone_number):
    """
    Нормалізує телефонні номери до стандартного формату
    Видаляє всі символи, крім цифр та символу '+'
    Якщо міжнародний код відсутній, функція додає код '+38'

    Parameters:
        phone_number(str)-рядок з телефонним номером

    Returns:
        (str) Нормалізований телефонний номер
    """
    pattern=r"[^+\d]"
    replacement=r""
    formatted_phone = re.sub(pattern, replacement, phone_number)

    pattern1=r"^\+38"
    match1=re.search(pattern1, formatted_phone)

    pattern2=r"^38"
    match2=re.search(pattern2, formatted_phone)


    if match1 is not None:
        normalize=formatted_phone
    elif match2 is not None:
        normalize="+" + formatted_phone
    else:
        normalize="+38" + formatted_phone
        
    return normalize


numbers=[]

while True:
    number=input("Введіть номер:")
    if number == "exit":
        break
    else:
         numbers.append(number)

result = [normalize_phone(num) for num in numbers]
print(result)







