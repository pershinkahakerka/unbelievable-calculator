import time 
import def_files

#приветствие
print('Калькулятор')

#включаем цикл
while True:

    #выбор дейстия
    def_files.start(int)

    #забираем ответ
    answer = int(input())

    #закрываем цикл если ответ 0
    if answer == 0:
        print('Ну выходим, освобождаем')
        break

    #если хотим что-то делать, то забираем цифры 
    number_1 = int(input('введите первую цифру ')) 
    number_2 = int(input('введите вторую цифру '))

    #выполняем отправку на функции
    def result():
        if answer == 1:
            return def_files.sum(number_1, number_2)
        elif answer == 2:
            return def_files.sub(number_1, number_2)
        elif answer == 3:
            return def_files.multi(number_1, number_2)
        elif answer == 4:
            return def_files.divis(number_1, number_2)
            
    #выводим решение       
    print('Решаем...' )
    time.sleep(1)
    print(f'Ваш ответ: {result()}')
    time.sleep(0,5)