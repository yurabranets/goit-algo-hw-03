import random

parameters_min=input("Введіть мінімальне можливе число:")
parameters_max=input("Введіть максимальне можливе число:")
parameters_quantity=input("Введіть кількість чисел, які потрібно вибрати:")



def get_numbers_ticket(min, max, quantity):
    """
    Генерує випадковий набір унікальних чисел у межах заданих параметрів

    Parameters:
        min (int): мінімальне можливе число (не менше 1)
        max (int): максимальне можливе число (не більше 1000)
        quantity (int): кількість чисел, які потрібно вибрати

    Returns:
        list:
        Відсортований список унікальних випадкових чисел
        або
        Якщо параметри некоректні- пустий список
    """
    numbers=set()
    try:
        max=int(max)
        min=int(min)
        quantity=int(quantity)
    except ValueError:
        return []
    
    if min < 1 or max > 1000 or quantity > (max- min + 1) or quantity < 1 or min > max:
        return []
    
    while len(numbers) != quantity:
        number=random.randint(min, max)
        numbers.add(number)
    numbers=list(numbers)
    numbers.sort()
    return numbers

result=get_numbers_ticket(parameters_min, parameters_max, parameters_quantity)
print(result)
    