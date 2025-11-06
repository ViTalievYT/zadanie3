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


def knights_collision(first_coll, second_coll):
    """
    Возвращает минимальное число ходов, за которое два коня встретятся.
    first, second — начальные координаты (x, y).
    """
    if first_coll == second_coll:
        return 0

    moves = [
        (2, 1), (1, 2), (-1, 2), (-2, 1),
        (-2, -1), (-1, -2), (1, -2), (2, -1)
    ]

    # BFS для обоих коней одновременно
    queue1 = deque([(first_coll[0], first_coll[1], 0)])
    queue2 = deque([(second_coll[0], second_coll[1], 0)])
    visited1 = {first_coll: 0}
    visited2 = {second_coll: 0}

    while queue1 or queue2:
        # Ходы первого коня
        if queue1:
            x1, y1, d1 = queue1.popleft()
            for dx, dy in moves:
                nx1, ny1 = x1 + dx, y1 + dy
                if 1 <= nx1 <= 8 and 1 <= ny1 <= 8 and (nx1, ny1) not in visited1:
                    visited1[(nx1, ny1)] = d1 + 1
                    queue1.append((nx1, ny1, d1 + 1))
                    # Если второму коню уже известен путь до этой клетки — встретились
                    if (nx1, ny1) in visited2:
                        return d1 + 1 + visited2[(nx1, ny1)]

        # Ходы второго коня
        if queue2:
            x2, y2, d2 = queue2.popleft()
            for dx, dy in moves:
                nx2, ny2 = x2 + dx, y2 + dy
                if 1 <= nx2 <= 8 and 1 <= ny2 <= 8 and (nx2, ny2) not in visited2:
                    visited2[(nx2, ny2)] = d2 + 1
                    queue2.append((nx2, ny2, d2 + 1))
                    # Если первый конь уже был здесь — встретились
                    if (nx2, ny2) in visited1:
                        return d2 + 1 + visited1[(nx2, ny2)]

    return -1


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
