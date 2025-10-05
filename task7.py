import random
import matplotlib.pyplot as plt
from collections import Counter
import numpy as np

# --- теоретичні імовірності ---
theoretical_probs = {
    2: 2.78,
    3: 5.56,
    4: 8.33,
    5: 11.11,
    6: 13.89,
    7: 16.67,
    8: 13.89,
    9: 11.11,
    10: 8.33,
    11: 5.56,
    12: 2.78
}

def monte_carlo_simulation(num_trials):
    results = [random.randint(1, 6) + random.randint(1, 6) for _ in range(num_trials)]
    counts = Counter(results)
    probs = {s: (counts[s] / num_trials) * 100 for s in range(2, 13)}
    errors = [abs(probs[s] - theoretical_probs[s]) for s in range(2, 13)]

    return np.mean(errors)

# --- Параметри ---
trial_counts = [500, 1_000, 5_000, 10_000, 50_000, 100_000, 500_000]
num_repeats = 20  # кількість незалежних запусків

avg_errors = []
std_devs = []

print("=== 🎲 Аналіз середньої похибки при багатьох симуляціях ===\n")
print(f"{'Кількість кидків':<15}{'Середня похибка (%)':<20}{'С. відхилення (%)'}")
print("-" * 50)

for n in trial_counts:
    errors = [monte_carlo_simulation(n) for _ in range(num_repeats)]
    mean_err = np.mean(errors)
    std_err = np.std(errors)
    avg_errors.append(mean_err)
    std_devs.append(std_err)
    print(f"{n:<15,}{mean_err:<20.4f}{std_err:.4f}")

# --- тут пішла ізуалізація ---
plt.figure(figsize=(9, 5))

# середня похибка (синя лінія)
plt.plot(
    trial_counts, avg_errors, marker="o", color="#1f77b4", linewidth=2,
    label="Середня похибка (20 симуляцій)"
)

# жіапазон стандартного відхилення (світло-блакитний пояс)
lower = np.array(avg_errors) - np.array(std_devs)
upper = np.array(avg_errors) + np.array(std_devs)
plt.fill_between(trial_counts, lower, upper, color="#1f77b4", alpha=0.2, label="±1σ (розкид результатів)")

# теоретична залежність ~1/√N
theoretical_curve = [avg_errors[0] * np.sqrt(trial_counts[0]) / np.sqrt(n) for n in trial_counts]
plt.plot(trial_counts, theoretical_curve, "--", color="orange", linewidth=2, label="Теоретична крива ~ 1/√N")

plt.xscale("log")
plt.title("Середня похибка методу Монте-Карло при багатьох симуляціях")
plt.xlabel("Кількість кидків (логарифмічна шкала)")
plt.ylabel("Середня похибка (%)")
plt.legend()
plt.grid(True, which="both", ls="--", alpha=0.5)
plt.show()