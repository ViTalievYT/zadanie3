from collections import deque


def knight_move(start_move, finish_move):
    """
    Возвращает минимальное количество ходов от позиции Start и Finish.
    start_move, finish_move - кортежи (x, y), 1 <= x, y <= 8.
    """
    if start_move == finish_move:
        return 0

    moves = [
        (2, 1), (1, 2), (-1, 2), (-2, 1),
        (-2, -1), (-1, -2), (1, -2), (2, -1)
    ]

    queue = deque([(start_move[0], start_move[1], 0)])
    visited = {start_move}

    while queue:
        x, y, dist = queue.popleft()
        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            if (nx, ny) == finish_move:
                return dist + 1
            if 1 <= nx <= 8 and 1 <= ny <= 8 and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append((nx, ny, dist + 1))

    return -1  # Пути не существует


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
