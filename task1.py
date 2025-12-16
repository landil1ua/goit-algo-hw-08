import heapq


def minimize_cost(cables):
    # Якщо кабелів немає або лише один, витрати на з'єднання 0
    if len(cables) <= 1:
        return 0

    # Створюємо мінімальну купу з довжин кабелів
    heapq.heapify(cables)

    total_cost = 0

    # Поки в купі більше одного кабелю
    while len(cables) > 1:
        # Дістаємо два найменші кабелі
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)

        # Обчислюємо вартість їх з'єднання
        cost = first + second
        total_cost += cost

        # Додаємо новий об'єднаний кабель назад у купу
        heapq.heappush(cables, cost)

        # Виводимо проміжний результат для наочності (опціонально)
        print(
            f"З'єднуємо {first} та {second}, вартість: {cost}, "
            f"сумарні витрати: {total_cost}"
        )

    return total_cost


if __name__ == "__main__":
    # Тестовий набір кабелів
    cables = [4, 3, 2, 6]
    print("Початкові кабелі:", cables)

    cost = minimize_cost(cables)
    print(f"Мінімальні витрати на з'єднання: {cost}")
