def sum_negative_between_min_max(arr):
    if not arr or len(arr) < 3:
        return 0
        
    # Находим индексы минимального и максимального элементов
    min_idx = arr.index(min(arr))
    max_idx = arr.index(max(arr))
    
    # Определяем границы диапазона (не включая сами элементы)
    start = min(min_idx, max_idx) + 1
    end = max(min_idx, max_idx)
    
    # Считаем сумму отрицательных элементов в этом промежутке
    negative_sum = sum(x for x in arr[start:end] if x < 0)
    return negative_sum

# Тестирование работы алгоритма
if __name__ == "__main__":
    test_array = [4, -3, 10, -2, -5, 1, -8, 7, -1, 3]
    # Элементы между 10 (max) и -8 (min): -2, -5, 1
    # Отрицательные из них: -2 и -5. Их сумма = -7
    
    result = sum_negative_between_min_max(test_array)
    print(f"Исходный массив: {test_array}")
    print(f"Сумма отрицательных элементов между min и max: {result}")
