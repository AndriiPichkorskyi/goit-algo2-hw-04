import networkx as nx
import matplotlib.pyplot as plt
from collections import deque



# edmonds_karp
def bfs(capacity_matrix, flow_matrix, source, sink, parent):
    visited = [False] * len(capacity_matrix)
    queue = deque([source])
    visited[source] = True

    while queue:
        current_node = queue.popleft()

        for neighbor in range(len(capacity_matrix)):
            # Перевірка, чи є залишкова пропускна здатність у каналі
            if (
                not visited[neighbor]
                and capacity_matrix[current_node][neighbor]
                - flow_matrix[current_node][neighbor]
                > 0
            ):
                parent[neighbor] = current_node
                visited[neighbor] = True
                if neighbor == sink:
                    return True
                queue.append(neighbor)

    return False


# Основна функція для обчислення максимального потоку
def edmonds_karp(capacity_matrix, source, sink):
    num_nodes = len(capacity_matrix)
    flow_matrix = [
        [0] * num_nodes for _ in range(num_nodes)
    ]  # Ініціалізуємо матрицю потоку нулем
    parent = [-1] * num_nodes
    max_flow = 0

    # Поки є збільшуючий шлях, додаємо потік
    while bfs(capacity_matrix, flow_matrix, source, sink, parent):
        # Знаходимо мінімальну пропускну здатність уздовж знайденого шляху (вузьке місце)
        path_flow = float("Inf")
        current_node = sink

        while current_node != source:
            previous_node = parent[current_node]
            path_flow = min(
                path_flow,
                capacity_matrix[previous_node][current_node]
                - flow_matrix[previous_node][current_node],
            )
            current_node = previous_node

        # Оновлюємо потік уздовж шляху, враховуючи зворотний потік
        current_node = sink
        while current_node != source:
            previous_node = parent[current_node]
            flow_matrix[previous_node][current_node] += path_flow
            flow_matrix[current_node][previous_node] -= path_flow
            current_node = previous_node

        # Збільшуємо максимальний потік
        max_flow += path_flow

    return max_flow

if __name__ == "__main__":
    # Створюємо граф
    G = nx.DiGraph()

    # Додаємо ребра з пропускною здатністю
    edges = [
        ("Термінал 1","Склад 1",25),
        ("Термінал 1","Склад 2",20),
        ("Термінал 1","Склад 3",15),
        ("Термінал 2","Склад 3",15),
        ("Термінал 2","Склад 4",30),
        ("Термінал 2","Склад 2",10),
        ("Склад 1","Магазин 1",15),
        ("Склад 1","Магазин 2",10),
        ("Склад 1","Магазин 3",20),
        ("Склад 2","Магазин 4",15),
        ("Склад 2","Магазин 5",10),
        ("Склад 2","Магазин 6",25),
        ("Склад 3","Магазин 7",20),
        ("Склад 3","Магазин 8",15),
        ("Склад 3","Магазин 9",10),
        ("Склад 4","Магазин 10",20),
        ("Склад 4","Магазин 11",10),
        ("Склад 4","Магазин 12",15),
        ("Склад 4","Магазин 13",5),
        ("Склад 4","Магазин 14",10),
    ]

    # Додаємо всі ребра до графа
    G.add_weighted_edges_from(edges)

    # Позиції для малювання графа
    pos = nx.nx_agraph.graphviz_layout(G, prog='dot')  # 'dot' для top-to-bottom

    
    # Малюємо граф
    plt.figure(figsize=(20, 5))
    nx.draw(G, pos, with_labels=True, node_size=2000, node_color="skyblue", font_size=12, font_weight="bold", arrows=True)
    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    # Відображаємо граф
    plt.show()

    # Список усіх вузлів
    nodes = list(G.nodes)
    capacity_matrix = nx.to_numpy_array(G, nodelist=nodes, weight='weight')

    # --- Запуск для кожної пари (Термінал, Магазин) ---
    terminals = ["Термінал 1", "Термінал 2"]
    markets = [f"Магазин {i}" for i in range(1, 15)]

    results = []

    for t in terminals:
        for m in markets:
            if nx.has_path(G, t, m):  # якщо існує шлях
                source = nodes.index(t)
                sink = nodes.index(m)
                flow = edmonds_karp(capacity_matrix, source, sink)
                results.append((t, m, flow))
            else:
                results.append((t, m, 0))

    # --- Вивід результатів ---
    print(f"{'Термінал':<12} {'Магазин':<12} {'Фактичний Потік'}")
    print("-" * 40)
    for r in results:
        print(f"{r[0]:<12} {r[1]:<12} {r[2]}")

    # --- Аналіз ---
    max_flow_total = sum(r[2] for r in results)
    print("\nЗагальний потік через систему:", max_flow_total)
