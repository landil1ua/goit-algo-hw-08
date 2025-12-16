import heapq


def merge_k_lists(lists):
    if not lists:
        return []

    # Результат - відсортований список
    merged_list = []

    # Мінімальна купа для зберігання поточних елементів з кожного списку
    # Зберігаємо кортежі (значення, індекс_списку, ідекс_елемента_в_списку)
    min_heap = []

    # Ініціалізація купи першими елементами кожного списку
    for i in range(len(lists)):
        if lists[i]:  # Перевіряємо, чи список не порожній
            heapq.heappush(min_heap, (lists[i][0], i, 0))

    # Поки купа не порожня
    while min_heap:
        # Дістаємо найменший елемент
        val, list_idx, element_idx = heapq.heappop(min_heap)

        # Додаємо значення до результату
        merged_list.append(val)

        # Якщо в поточному списку ще є елементи, додаємо наступний до купи
        if element_idx + 1 < len(lists[list_idx]):
            next_val = lists[list_idx][element_idx + 1]
            heapq.heappush(min_heap, (next_val, list_idx, element_idx + 1))

    return merged_list


if __name__ == "__main__":
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    print("Вхідні списки:", lists)

    merged_list = merge_k_lists(lists)
    print("Відсортований список:", merged_list)
