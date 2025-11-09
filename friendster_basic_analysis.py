import networkx as nx
import matplotlib.pyplot as plt
import collections
import time
import os

print("Завантаження основної мережі Friendster (обмежена вибірка)...")
start_time = time.time()

# Шлях до файлів
data_path = "D:/Friendster social network and ground-truth communities/communities/"

try:
    # Читаємо тільки перші 10 000 000 мільйонів рядків для аналізу
    G = nx.Graph()
    max_edges = 10000000  # Обмеження для швидкості
    edge_count = 0
    
    with open(data_path + 'com-friendster.ungraph.txt', 'r') as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
                
            parts = line.strip().split()
            if len(parts) >= 2:
                node1 = int(parts[0])
                node2 = int(parts[1])
                G.add_edge(node1, node2)
                edge_count += 1
                
                if edge_count >= max_edges:
                    break
                    
            # Прогрес кожні 1000000 ребер
            if edge_count % 100000 == 0:
                print(f"Завантажено {edge_count:,} ребер...")
    
    print(f"Час завантаження: {time.time() - start_time:.2f} секунд")
    print(f"Завантажено {edge_count:,} ребер з {G.number_of_nodes():,} вузлів")

except FileNotFoundError:
    print("Помилка: Файл com-friendster.ungraph.txt не знайдено!")
    print("Переконайтесь, що файл знаходиться в папці:", data_path)
    exit()
except Exception as e:
    print(f"Помилка при завантаженні: {e}")
    exit()

print("\n=== БАЗОВИЙ АНАЛІЗ МЕРЕЖІ ===")
print(f"Кількість вузлів: {G.number_of_nodes():,}")
print(f"Кількість ребер: {G.number_of_edges():,}")
print(f"Щільність мережі: {nx.density(G):.10f}")

# Аналіз ступенів вузлів (обмежимо для швидкості)
print("\nОбчислення розподілу ступенів...")
degrees = [d for n, d in G.degree()]

print(f"Максимальний ступінь: {max(degrees)}")
print(f"Мінімальний ступінь: {min(degrees)}")
print(f"Середній ступінь: {sum(degrees)/len(degrees):.2f}")

# Графік розподілу ступенів
plt.figure(figsize=(12, 4))

plt.subplot(1, 2, 1)
plt.hist(degrees, bins=50, alpha=0.7, color='skyblue', edgecolor='black')
plt.xlabel('Ступінь')
plt.ylabel('Кількість вузлів')
plt.title(f'Розподіл ступенів ({len(degrees):,} вузлів)')
plt.yscale('log')

plt.subplot(1, 2, 2)
# Лог-лог графік для ступенів > 0
degrees_positive = [d for d in degrees if d > 0]
plt.hist(degrees_positive, bins=50, alpha=0.7, color='lightcoral', edgecolor='black', log=True)
plt.xlabel('Ступінь')
plt.ylabel('Кількість вузлів (лог)')
plt.title('Лог-розподіл ступенів (>0)')

plt.tight_layout()
plt.savefig('degree_distribution_small.png', dpi=300, bbox_inches='tight')
plt.show()

# Простий аналіз зв'язності на малій вибірці
print("\n=== АНАЛІЗ ЗВ'ЯЗНОСТІ ===")
if nx.is_connected(G):
    print("Мережа є зв'язною")
else:
    print("Мережа не є зв'язною")
    # Для великих мереж використовуємо наближений підхід
    try:
        connected_components = list(nx.connected_components(G))
        giant_component = max(connected_components, key=len)
        print(f"Кількість компонентів зв'язності: {len(connected_components)}")
        print(f"Розмір найбільшої компоненти: {len(giant_component):,} вузлів")
        print(f"Відсоток у гігантській компоненті: {len(giant_component)/G.number_of_nodes()*100:.2f}%")
    except:
        print("Аналіз зв'язності занадто повільний для цього розміру")

# Додаткові метрики
print("\n=== ДОДАТКОВІ МЕТРИКИ ===")
print(f"Середній кластеринговий коефіцієнт: {nx.average_clustering(G):.4f}")

# Топ-10 вузлів за ступенем
print("\nТоп-10 вузлів за ступенем:")
degree_dict = dict(G.degree())
top_nodes = sorted(degree_dict.items(), key=lambda x: x[1], reverse=True)[:10]
for i, (node, degree) in enumerate(top_nodes, 1):
    print(f"{i}. Вузол {node}: ступінь {degree}")

print("\nАналіз завершено!")