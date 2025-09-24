from collections import deque

def process_list():

    user_input = input("Введіть елементи списку через пробіл: ")
    elements = user_input.split()

    dq = deque(elements)


    left_elem = input("Введіть елемент для додавання зліва: ")
    right_elem = input("Введіть елемент для додавання справа: ")


    dq.appendleft(left_elem)
    dq.append(right_elem)


    print("Оновлений список:", list(dq))



process_list()
