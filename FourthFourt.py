def remove_duplicates():

    user_input = input("Введіть елементи списку через пробіл: ")
    elements = user_input.split()

    result = []
    for elem in elements:
        if elem not in result:
            result.append(elem)


    print("Список без повторів:", result)
    return result



remove_duplicates()
