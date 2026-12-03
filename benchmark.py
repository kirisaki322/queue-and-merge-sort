"""Compare merge sort and bubble sort on identical random inputs."""

import csv
from pathlib import Path
from random import Random
from statistics import median
from timeit import Timer

from bubble_sort import bubble_sort
from merge_sort import merge_sort


ROOT = Path(__file__).resolve().parent
SIZES = (10, 100, 500, 1000, 2000)
REPEATS = 7


def measure():
    random = Random(42)
    for size in SIZES:
        items = [random.randint(-10_000, 10_000) for _ in range(size)]
        expected = sorted(items)
        assert merge_sort(items) == bubble_sort(items) == expected
        merge_calls = max(40, 30_000 // size)
        bubble_calls = max(1, 100_000 // (size * size))
        merge = Timer(lambda: merge_sort(items)).repeat(REPEATS, merge_calls)
        bubble = Timer(lambda: bubble_sort(items)).repeat(REPEATS, bubble_calls)
        yield size, merge_calls, bubble_calls, median(merge) * 1000 / merge_calls, median(bubble) * 1000 / bubble_calls


def save_results(rows):
    import matplotlib

    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FixedLocator, ScalarFormatter

    sizes, _, _, merge, bubble = zip(*rows)
    figure, axis = plt.subplots(figsize=(8, 4.8), layout='constrained')
    figure.patch.set_facecolor('#f4f7fc')
    axis.plot(sizes, merge, color='#2458a6', marker='o', label='Сортировка слиянием')
    axis.plot(sizes, bubble, color='#a34b1b', marker='s', label='Пузырьковая сортировка')
    axis.set(title='Сортировка слиянием и пузырьком', xscale='log', yscale='log',
             xlabel='Размер списка, элементов', ylabel='Медианное время одного вызова, мс')
    axis.xaxis.set_major_locator(FixedLocator(sizes))
    axis.xaxis.set_major_formatter(ScalarFormatter())
    axis.grid(alpha=0.25)
    axis.legend(loc='upper left', frameon=False)
    figure.savefig(ROOT / 'benchmark.png', dpi=180)
    plt.close(figure)

    with (ROOT / 'benchmark.csv').open('w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(('size', 'merge_calls_per_repeat', 'bubble_calls_per_repeat', 'merge_ms', 'bubble_ms'))
        writer.writerows(rows)

    size, _, _, merge_ms, bubble_ms = rows[-1]
    lines = [
        '# Результаты замеров', '',
        'Для каждого размера оба алгоритма получили один и тот же список случайных целых чисел из диапазона от −10 000 до 10 000. Начальное значение генератора — 42. Создание входных списков и проверка результатов исключены из замера. Копирование внутри каждой функции входит в замер.', '',
        'В таблице показана медиана времени одного вызова по семи сериям `timeit`. Число вызовов в серии указано в CSV.', '',
        '| Элементы | Слиянием, мс | Пузырьком, мс | Пузырьком / слиянием |', '|---:|---:|---:|---:|',
        *(f'| {n} | {m:.4f} | {b:.4f} | {b / m:.2f} |' for n, _, _, m, b in rows), '',
        '![График сравнения](benchmark.png)', '',
        'Обе оси графика логарифмические. Слияние проходит по каждому элементу на каждом уровне рекурсии, так что его время растёт как Θ(n log n). У пузырьковой сортировки на случайных списках число сравнений растёт квадратично. На небольших или уже отсортированных списках ранняя остановка пузырьковой сортировки может дать ей преимущество.', '',
        f'Для {size} элементов MergeSort занял {merge_ms:.2f} мс, пузырьковая сортировка — {bubble_ms:.2f} мс. В этом замере отношение времени пузырьковой сортировки ко времени MergeSort составило {bubble_ms / merge_ms:.2f}.', '',
    ]
    (ROOT / 'results.md').write_text('\n'.join(lines), encoding='utf-8')


if __name__ == '__main__':
    save_results(list(measure()))
