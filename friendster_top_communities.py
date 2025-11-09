import matplotlib.pyplot as plt
import numpy as np
import time
import os

print("Завантаження топ-5000 спільнот Friendster...")

# Шлях до файлів
data_path = "D:/Friendster social network and ground-truth communities/communities/"

try:
    # Завантаження топ спільнот
    top_communities = []
    with open(data_path + 'com-friendster.top5000.cmty.txt', 'r') as f:
        for line in f:
            nodes = list(map(int, line.strip().split()))
            top_communities.append(nodes)

    print(f"Завантажено {len(top_communities)} спільнот з топ-5000")

except FileNotFoundError:
    print("Помилка: Файл com-friendster.top5000.cmty.txt не знайдено!")
    exit()
except Exception as e:
    print(f"Помилка при завантаженні: {e}")
    exit()

# Аналіз розмірів спільнот
top_sizes = [len(comm) for comm in top_communities]

print("\n=== АНАЛІЗ ТОП-5000 СПІЛЬНОТ ===")
print(f"Загальний розмір всіх спільнот: {sum(top_sizes):,}")
print(f"Середній розмір спільноти: {np.mean(top_sizes):.2f}")
print(f"Медіанний розмір спільноти: {np.median(top_sizes):.2f}")
print(f"Максимальний розмір: {max(top_sizes)}")
print(f"Мінімальний розмір: {min(top_sizes)}")

# Детальна статистика
print(f"Стандартне відхилення: {np.std(top_sizes):.2f}")
print(f"25-й перцентиль: {np.percentile(top_sizes, 25):.2f}")
print(f"75-й перцентиль: {np.percentile(top_sizes, 75):.2f}")

# Графіки для топ спільнот
plt.figure(figsize=(15, 10))

# 1. Розподіл розмірів
plt.subplot(2, 2, 1)
plt.hist(top_sizes, bins=50, alpha=0.7, color='teal', edgecolor='black')
plt.xlabel('Розмір спільноти')
plt.ylabel('Кількість')
plt.title('Розподіл розмірів топ-5000 спільнот')

# 2. Кумулятивний розподіл
plt.subplot(2, 2, 2)
sorted_sizes = sorted(top_sizes)
y = np.arange(len(sorted_sizes)) / float(len(sorted_sizes))
plt.plot(sorted_sizes, y, linewidth=2, color='red')
plt.xlabel('Розмір спільноти')
plt.ylabel('Кумулятивна частка')
plt.title('Кумулятивний розподіл розмірів')
plt.grid(True, alpha=0.3)

# 3. Топ-50 найбільших спільнот
plt.subplot(2, 2, 3)
top_50_sizes = sorted_sizes[-50:][::-1]
plt.bar(range(50), top_50_sizes, color='darkorange', alpha=0.7)
plt.xlabel('Ранг (топ-50)')
plt.ylabel('Розмір')
plt.title('Топ-50 найбільших спільнот')
plt.xticks(range(0, 50, 5))

# 4. Box plot
plt.subplot(2, 2, 4)
plt.boxplot(top_sizes, vert=True, patch_artist=True, 
           boxprops=dict(facecolor='lightblue', color='blue'),
           medianprops=dict(color='red'))
plt.ylabel('Розмір спільноти')
plt.title('Box plot розмірів спільнот')

plt.tight_layout()
plt.savefig('top_communities_analysis.png', dpi=300, bbox_inches='tight')
plt.show()

# Аналіз найбільших спільнот
print("\n=== ТОП-10 НАЙБІЛЬШИХ СПІЛЬНОТ ===")
largest_indices = np.argsort(top_sizes)[-10:][::-1]
for i, idx in enumerate(largest_indices, 1):
    print(f"{i}. Спільнота {idx}: {top_sizes[idx]} членів")

print("\nАналіз топ спільнот завершено!")