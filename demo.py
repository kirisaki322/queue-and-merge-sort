"""Print task completion times and a MergeSort example."""

from merge_sort import merge_sort
from task_queue import simulate_tasks


def main():
    tasks = [('Загрузка данных', 3), ('Обработка', 2), ('Сохранение результата', 4)]
    for name, start, finish in simulate_tasks(tasks):
        print(f'{name} — старт в {start} с, завершение в {finish} с')
    items = [7, -2, 4, 4, 1]
    print(f'MergeSort — {items} → {merge_sort(items)}')


if __name__ == '__main__':
    main()
