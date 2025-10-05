items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(items, budget):
    """Selects items by descending calories-to-cost ratio."""
    sorted_items = sorted(
        items.items(),
        key=lambda x: x[1]["calories"] / x[1]["cost"],
        reverse=True
    )

    print("\n📊 Співвідношення калорій до ціни:")
    for name, data in sorted_items:
        ratio = data["calories"] / data["cost"]
        print(f"  {name:<10} — {ratio:.2f} кал/грн")

    total_cost = 0
    total_calories = 0
    chosen = []

    for name, data in sorted_items:
        if total_cost + data["cost"] <= budget:
            chosen.append(name)
            total_cost += data["cost"]
            total_calories += data["calories"]

    return {
        "chosen": chosen,
        "total_cost": total_cost,
        "total_calories": total_calories,
    }


def dp_01_knapsack(items, budget):
    """Dynamic programming — each item can be chosen only once."""
    names = list(items.keys())
    n = len(names)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        cost = items[names[i - 1]]["cost"]
        cal = items[names[i - 1]]["calories"]
        for w in range(budget + 1):
            if cost <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - cost] + cal)
            else:
                dp[i][w] = dp[i - 1][w]

    # Backtrack chosen items
    w = budget
    chosen = []
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen.append(names[i - 1])
            w -= items[names[i - 1]]["cost"]
    chosen.reverse()

    return {
        "chosen": chosen,
        "total_cost": sum(items[i]["cost"] for i in chosen),
        "total_calories": dp[n][budget],
    }


def dp_unbounded_knapsack(items, budget):
    """Dynamic programming — you can buy unlimited amount of each dish."""
    dp = [0] * (budget + 1)
    chosen_items = [[] for _ in range(budget + 1)]

    for w in range(1, budget + 1):
        for name, data in items.items():
            cost = data["cost"]
            cal = data["calories"]
            if cost <= w:
                new_cal = dp[w - cost] + cal
                if new_cal > dp[w]:
                    dp[w] = new_cal
                    chosen_items[w] = chosen_items[w - cost] + [name]

    return {
        "chosen": chosen_items[budget],
        "total_cost": sum(items[i]["cost"] for i in chosen_items[budget]),
        "total_calories": dp[budget],
    }


if __name__ == "__main__":
    print("=== 🍔 Задача вибору їжі ===")

    # Show available menu first
    print("\n📋 Доступні страви:")
    print(f"{'Страва':<12}{'Ціна (грн)':<12}{'Калорійність'}")
    print("-" * 36)
    for name, data in items.items():
        print(f"{name:<12}{data['cost']:<12}{data['calories']}")

    # Ask for user budget
    budget = int(input("\n💰 Введіть свій бюджет: "))

    # Greedy algorithm
    print("\n--- Жадібний алгоритм ---")
    greedy_result = greedy_algorithm(items, budget)
    print(f"\nОбрані страви: {greedy_result['chosen']}")
    print(f"Загальна вартість: {greedy_result['total_cost']}")
    print(f"Сумарна калорійність: {greedy_result['total_calories']}")

    # DP (0/1)
    print("\n--- Динамічне програмування (0/1) — кожну страву лише один раз ---")
    dp_01_result = dp_01_knapsack(items, budget)
    print(f"Обрані страви: {dp_01_result['chosen']}")
    print(f"Загальна вартість: {dp_01_result['total_cost']}")
    print(f"Сумарна калорійність: {dp_01_result['total_calories']}")

    # DP (Unbounded)
    print("\n--- Динамічне програмування (без обмежень) — можна брати кілька однакових страв ---")
    dp_unbounded_result = dp_unbounded_knapsack(items, budget)
    print(f"Обрані страви: {dp_unbounded_result['chosen']}")
    print(f"Загальна вартість: {dp_unbounded_result['total_cost']}")
    print(f"Сумарна калорійність: {dp_unbounded_result['total_calories']}")

    # Summary comparison
    print("\n📊 Порівняння результатів:")
    print(f"Жадібний алгоритм: {greedy_result['total_calories']} калорій")
    print(f"ДП (0/1): {dp_01_result['total_calories']} калорій")
    print(f"ДП (без обмежень): {dp_unbounded_result['total_calories']} калорій")

    best = max(
        [("Жадібний", greedy_result["total_calories"]),
         ("ДП (0/1)", dp_01_result["total_calories"]),
         ("ДП (без обмежень)", dp_unbounded_result["total_calories"])],
        key=lambda x: x[1]
    )

    print(f"\n🏆 Найкращий підхід: {best[0]} ({best[1]} калорій).")

    # Analysis: compare Greedy vs DP
    print("\n🔍 Аналіз точності жадібного підходу:")
    if greedy_result["total_calories"] == dp_01_result["total_calories"]:
        print("⚖️ Жадібний алгоритм дав такий самий результат, як і ДП (0/1).")
    elif greedy_result["total_calories"] < dp_01_result["total_calories"]:
        print("📉 Жадібний алгоритм гірший — він не знайшов оптимальне поєднання страв.")
    else:
        print("🚀 Цікаво! Жадібний алгоритм виявився кращим (малоймовірно, але можливо).")