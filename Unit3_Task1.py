from datetime import datetime

def get_days_from_today(date):
    """
        Розраховує кількість днів між заданою датою і поточною датою

    Parameters:
        date (тип str)- приймає рядок дати у форматі 'РРРР-ММ-ДД'

    Returns:
        int: Кількість днів від заданої дати до поточної
            Якщо задана дата пізніша за поточну, результат від'ємний
            Якщо задана дата раніша за поточну результат додатній
            Якщо дати однакові результат 0

        None:
            Якщо дані ввели в неправильному формат
    """
    try:
        date=datetime.strptime(date, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        return None
    else:
        return (datetime.today().date() - date).days




while True:
    date_str=input("Введіть дату:")
    result=get_days_from_today(date_str)
    if result is None:
        print('Введіть дату у форматі "РРРР-ММ-ДД"')
    else:
        print(result)
        break


