#функция выбора действий
def start(answer: int):
    print('Что будем делать? \n 1-складывать \n 2-вычитать \n 3-умножать \n 4-делить \n 0-ничего не будем делать')
    
#функции самих действий
def sum(num_1: int, num_2: int): 
    return num_1 + num_2

def sub(num_1: int, num_2: int):
    return num_1 - num_2

def multi(num_1: int, num_2: int):
    return num_1 * num_2

def divis(num_1: int, num_2: int):
    try:
        return num_1 // num_2
    
    except ZeroDivisionError:
        return('Деление на ноль невозможно')
    

def end():
    return('Ну и все тогда')

