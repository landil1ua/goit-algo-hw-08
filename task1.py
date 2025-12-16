import heapq


def minimize_cost(cables, verbose: bool = False):
    # Якщо кабелів немає або лише один, витрати на з'єднання 0
    if not cables or len(cables) <= 1:
        return 0

    # Працюємо з копією, щоб не змінювати вхідний список
    heap = list(cables)
    heapq.heapify(heap)

    total_cost = 0

    # Поки в купі більше одного кабелю
    while len(heap) > 1:
        # Дістаємо два найменші кабелі
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)

        # Обчислюємо вартість їх з'єднання
        cost = first + second
        total_cost += cost

        # Додаємо новий об'єднаний кабель назад у купу
        heapq.heappush(heap, cost)

        # Виводимо проміжний результат для наочності (опціонально)
        if verbose:
            print(
                f"З'єднуємо {first} та {second}, вартість: {cost}, "
                f"сумарні витрати: {total_cost}"
            )

    return total_cost


if __name__ == "__main__":
    # Тестовий набір кабелів
    cables = [4, 3, 2, 6]
    print("Початкові кабелі:", cables)

    cost = minimize_cost(cables, verbose=True)
    print(f"Мінімальні витрати на з'єднання: {cost}")
