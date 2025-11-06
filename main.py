while True:
    choice_element = input(f"Меню программы:\n"
                           f"1. Минимальное количество ходов коня.\n"
                           f"2. Минимальное количество ходов до встречи двух коней.\n"
                           f"3. Выход.\n")

    try:
        choice_element = int(choice_element)
    except ValueError:
        print("Ошибка! Введено не число. Повторите ввод.")
        continue

    match choice_element:
        case 1:
            pass
        case 2:
            pass
        case 3:
            print("Завершение работы программы.")
            break
        case _:
            print("Пункт меню отсутствует.")
            continue
