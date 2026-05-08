import time
import random
import sys
import gc
sys.setrecursionlimit(1000000)
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr
def quicksort(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low < high:
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        pi = i + 1
        quicksort(arr, low, pi - 1)
        quicksort(arr, pi + 1, high)
    return arr
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
def merge_sort_wrapper(arr):
    return merge_sort(arr)
def builtin_sort(arr):
    arr.sort()
    return arr
def linear_search(arr, target):
    for i, v in enumerate(arr):
        if v == target:
            return i
    return -1

def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
def generate_array(size):
    return [random.randint(1, 1000000) for _ in range(size)]
def benchmark_sort(sort_func, sizes, repetitions=3):
    results = []
    for size in sizes:
        times = []
        for _ in range(repetitions):
            arr = generate_array(size)
            gc.disable()
            start = time.perf_counter()
            sort_func(arr)
            end = time.perf_counter()
            gc.enable()
            times.append((end - start) * 1000)
        avg = sum(times) / len(times)
        results.append(avg)
        print(f"  Размер {size}: {avg:.2f} мс")
    return results
def benchmark_search(search_func, arr, target, repetitions=1000):
    times = []
    for _ in range(repetitions):
        start = time.perf_counter()
        search_func(arr, target)
        end = time.perf_counter()
        times.append((end - start) * 1000)
    return sum(times) / len(times)
sizes_all = [1000, 5000, 10000, 50000, 100000]
sizes_bubble = [1000, 5000, 10000]

print("=" * 70)
print("РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ PYTHON (время в миллисекундах)")
print("=" * 70)
print()

print("--- АЛГОРИТМЫ СОРТИРОВКИ ---")
print()

print("Пузырьковая сортировка:")
bubble_times = benchmark_sort(bubble_sort, sizes_bubble, repetitions=2)
print()

print("Быстрая сортировка:")
quick_times = benchmark_sort(quicksort, sizes_all, repetitions=3)
print()

print("Сортировка слиянием:")
merge_times = benchmark_sort(merge_sort_wrapper, sizes_all, repetitions=3)
print()

print("Встроенная sort():")
builtin_times = benchmark_sort(builtin_sort, sizes_all, repetitions=3)
print()

print("--- ИТОГОВАЯ ТАБЛИЦА ---")
print()
header = "Алгоритм".ljust(22) + "| " + " | ".join([str(s).rjust(10) for s in sizes_all])
print(header)
print("-" * len(header))

row = "Пузырьковая сортировка".ljust(22) + "| "
for i, s in enumerate(sizes_all):
    if i < len(bubble_times):
        row += f"{bubble_times[i]:10.2f} | "
    else:
        row += f"{'-':>10} | "
print(row)

row = "Быстрая сортировка".ljust(22) + "| " + " | ".join([f"{t:10.2f}" for t in quick_times])
print(row)

row = "Сортировка слиянием".ljust(22) + "| " + " | ".join([f"{t:10.2f}" for t in merge_times])
print(row)

row = "Встроенная sort()".ljust(22) + "| " + " | ".join([f"{t:10.2f}" for t in builtin_times])
print(row)

print()
print("--- АЛГОРИТМЫ ПОИСКА (на массиве 100000 элементов) ---")
print()

arr = generate_array(100000)
sorted_arr = sorted(arr)
target_linear = -1
target_binary = sorted_arr[random.randint(0, len(sorted_arr) - 1)]

linear_time = benchmark_search(linear_search, arr, target_linear, repetitions=100)
binary_time = benchmark_search(binary_search, sorted_arr, target_binary, repetitions=1000)

print(f"Линейный поиск (худший случай): {linear_time:.4f} мс")
print(f"Бинарный поиск:                 {binary_time:.4f} мс")

print()
print("=" * 70)
print("ГОТОВО")
input("Нажмите Enter для выхода...")
