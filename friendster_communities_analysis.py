import matplotlib.pyplot as plt
import collections
import time
import os

print("Завантаження спільнот Friendster...")

# Шлях до файлів
data_path = "D:/Friendster social network and ground-truth communities/communities/"

try:
    # Завантаження спільнот
    communities = []
    with open(data_path + 'com-friendster.all.cmty.txt', 'r') as f:
        for line in f:
            nodes = list(map(int, line.strip().split()))
            communities.append(nodes)

    print(f"Завантажено {len(communities):,} спільнот")

except FileNotFoundError:
    print("Помилка: Файл com-friendster.all.cmty.txt не знайдено!")
    exit()
except Exception as e:
    print(f"Помилка при завантаженні: {e}")
    exit()

# Аналіз розмірів спільнот
community_sizes = [len(comm) for comm in communities]

print("\n=== АНАЛІЗ СПІЛЬНОТ ===")
print(f"Загальна кількість спільнот: {len(communities):,}")
print(f"Середній розмір спільноти: {sum(community_sizes)/len(community_sizes):.2f}")
print(f"Максимальний розмір спільноти: {max(community_sizes)}")
print(f"Мінімальний розмір спільноти: {min(community_sizes)}")

# Графіки розподілу розмірів спільнот
plt.figure(figsize=(15, 5))

plt.subplot(1, 3, 1)
plt.hist(community_sizes, bins=50, alpha=0.7, color='lightgreen', edgecolor='black')
plt.xlabel('Розмір спільноти')
plt.ylabel('Кількість')
plt.title('Розподіл розмірів спільнот')

plt.subplot(1, 3, 2)
plt.hist(community_sizes, bins=50, alpha=0.7, color='orange', edgecolor='black', log=True)
plt.xlabel('Розмір спільноти')
plt.ylabel('Кількість (лог)')
plt.title('Лог-розподіл розмірів спільнот')

plt.subplot(1, 3, 3)
top_20_sizes = sorted(community_sizes, reverse=True)[:20]
plt.bar(range(len(top_20_sizes)), top_20_sizes, color='red', alpha=0.7)
plt.xlabel('Ранг спільноти')
plt.ylabel('Розмір')
plt.title('Топ-20 найбільших спільнот')
plt.xticks(range(0, 20, 2))

plt.tight_layout()
plt.savefig('communities_analysis.png', dpi=300, bbox_inches='tight')
plt.show()

# Аналіз унікальних вузлів
print("\n=== ДОДАТКОВИЙ АНАЛІЗ ===")
unique_nodes = set()
for comm in communities:
    unique_nodes.update(comm)
print(f"Унікальних вузлів у спільнотах: {len(unique_nodes):,}")

# Розподіл кількості спільнот на вузол
node_community_count = collections.defaultdict(int)
for comm in communities:
    for node in comm:
        node_community_count[node] += 1

membership_counts = list(node_community_count.values())
print(f"Середня кількість спільнот на вузол: {sum(membership_counts)/len(membership_counts):.2f}")

plt.figure(figsize=(10, 6))
plt.hist(membership_counts, bins=50, alpha=0.7, color='purple', edgecolor='black')
plt.xlabel('Кількість спільнот на вузол')
plt.ylabel('Кількість вузлів')
plt.title('Розподіл участі вузлів у спільнотах')
plt.yscale('log')
plt.savefig('node_community_membership.png', dpi=300, bbox_inches='tight')
plt.show()

print("\nАналіз спільнот завершено!")