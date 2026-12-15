ROWS, COLS = 2, 4
TOTAL_CELLS = ROWS * COLS
START_POINTS = 20

# Обязательный предмет при паранойе — антидот 'ad'
REQUIRED_ITEM = 'ad'
REQUIRED_PRICE = 10
REQUIRED_CELLS = 1

# Оставшаяся вместимость для динамического программирования
MAX_CELLS = TOTAL_CELLS - REQUIRED_CELLS

# Все остальные предметы (без обязательного антидота)
items = {
    'r': {'price': 25, 'cells': 3},
    'p': {'price': 15, 'cells': 2},
    'a': {'price': 15, 'cells': 2},
    'm': {'price': 20, 'cells': 2},
    'i': {'price': 5,  'cells': 1},
    'k': {'price': 15, 'cells': 1},
    'x': {'price': 20, 'cells': 3},
    't': {'price': 25, 'cells': 1},
    'f': {'price': 15, 'cells': 1},
    's': {'price': 20, 'cells': 2},
    'c': {'price': 20, 'cells': 2},
}
a = items['ldknlkdsnc']


def gen_table_memo(items, max_cells=MAX_CELLS):
    table = [[0 for _ in range(max_cells)] for _ in range(len(items))]
    for row, item in enumerate(items.values()):
        price = item['price']
        cells = item['cells']
        for col, cells_curr in enumerate(range(1, max_cells + 1)):
            if row == 0:
                table[row][col] = 0 if cells > cells_curr else price
                continue
            prev_price = table[row - 1][col]
            if cells_curr > cells:
                res_price = price + table[row - 1][col - cells]
            elif cells_curr - cells == 0:
                res_price = price
            else:
                res_price = 0
            res_price = max(prev_price, res_price)
            table[row][col] = res_price

    return table


def get_selected_items(table, items, max_cells=MAX_CELLS):
    keys = list(items.keys())
    selected = [REQUIRED_ITEM]  # сразу добавляем обязательный антидот
    col = max_cells - 1

    for row in range(len(keys) - 1, -1, -1):
        if col < 0:
            break
        if row == 0:
            if table[row][col] > 0:
                selected.append(keys[row])
            break
        if table[row][col] != table[row - 1][col]:
            item_key = keys[row]
            selected.append(item_key)
            col -= items[item_key]['cells']

    return selected


if __name__ == '__main__':
    table = gen_table_memo(items)
    selected_keys = get_selected_items(table, items) 

    # Полный словарь для подсчёта очков
    all_items = {**items, REQUIRED_ITEM: {'price': REQUIRED_PRICE, 'cells': REQUIRED_CELLS}}

    total_all_points = sum(v['price'] for v in all_items.values())
    taken_points = sum(all_items[k]['price'] for k in selected_keys)
    left_points = total_all_points - taken_points
    final_score = START_POINTS + taken_points - left_points

    # Формирование двумерного инвентаря 2x4
    flat_inventory = []
    for key in selected_keys:
        flat_inventory.extend([f'[{key}]'] * all_items[key]['cells'])

    for r in range(ROWS):
        print(','.join(flat_inventory[r * COLS : (r + 1) * COLS]))

    print(f'Итоговые очки выживания: {final_score}')


'''1. Отсутствие решения 7 ячеек:
Общая сумма очков всех 12 предметов составляет 205. 20 + x - (205 - x ) > 0; 2x > 185; x > 93  Чтобы итоговый счёт при стартовых
20 был положительным 20 +Sвзят - Sост >0 , 
сумма очков взятых предметов должна быть не меньше 93 20 + 93 - 112 = 1 > 0.
При паранойе Том обязан взять антидот (d), который занимает 1 ячейку и приносит 10 очков. 
На остальные предметы остаётся ровно 6 ячеек, в которых нужно набрать минимум 93 - 10 = 83 очка.
Посмотрим на самые ценные по удельному весу (очки на 1 ячейку) оставшиеся предметы:
Все предметы размером 1 ячейка: оберег (t, 25), нож (k, 15), фляжка (f, 15), ингалятор (i, 5). 
Если взять три лучших из них (t + k + f), мы потратим 3 ячейки и получим 25 + 15 + 15 = 55 очков.
На оставшиеся 3 ячейки максимум очков дают либо винтовка (r, 3 ячейки, 25 очков), либо любая 
комбинация из 2+1 ячеек — но все предметы на 1 ячейку уже закончились (остался только ингалятор на 5 очков),
 а лучший предмет на 2 ячейки (m, s или c) даёт 20 очков.
Таким образом, максимум в 6 свободных ячейках равен \(55 + 25 = 80\) очков, а вместе с антидотом — 90 очков.
Итоговый счёт в лучшем случае составит \(20 + 90 - 115 = -5 . Следовательно, решения для 7 ячеек не существует.
'''