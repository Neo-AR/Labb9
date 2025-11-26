from collections import deque

import numpy as np
import random as rd

import sys
import time

from lab3 import Stack

def generator_smezh(razm):
    matr_sm = np.matrix(np.array([abs(rd.randint(-1000, 1000)) % 2 for _ in range(razm * razm)]).reshape(razm, razm))

    for i in range(razm):
        matr_sm[i, i] = 0
        for j in range(razm):
            if i <= j:
                matr_sm[i, j] = matr_sm[j, i]

    # print("Матрица смежности:")
    # print(matr_sm)
    return matr_sm.tolist()

def matrix_to_adj_list(matrix):
    return [
        [j for j in range(len(matrix)) if matrix[i][j] != 0]
        for i in range(len(matrix))
    ]

# def bfs_1(matrix, start, end):
#     n = len(matrix)
    
#     if start == end:
#         return [start]
    
#     visited = set([start])
#     parent = {}  # словарь для хранения родительских вершин
#     queue = deque([start])
    
#     while queue:
#         current = queue.popleft()
        
#         # Проверяем всех соседей текущей вершины
#         for neighbor in range(n):
#             # Если есть ребро и вершина не посещена
#             if matrix[current][neighbor] == 1 and neighbor not in visited:
#                 visited.add(neighbor)
#                 parent[neighbor] = current
#                 queue.append(neighbor)
                
#                 # Если достигли конечной вершины
#                 if neighbor == end:
#                     # Восстанавливаем путь
#                     path = []
#                     node = end
#                     while node != start:
#                         path.append(node)
#                         node = parent[node]
#                     path.append(start)
#                     return path[::-1], len(path) 
    
#     return None  

# def bfs_2(adj_list, start, end):
#     n = len(adj_list)
    
#     if start == end:
#         return [start]
    
#     visited = set([start])
#     parent = {}  
#     queue = deque([start])
    
#     while queue:
#         current = queue.popleft()
        
#         for neighbor in adj_list[current]:
#             if neighbor not in visited:
#                 visited.add(neighbor)
#                 parent[neighbor] = current
#                 queue.append(neighbor)
                
                
#                 if neighbor == end:
                    
#                     path = []
#                     node = end
#                     while node != start:
#                         path.append(node)
#                         node = parent[node]
#                     path.append(start)
#                     return path[::-1], len(path)  
    
#     return None  


def bfs_distance_1(matrix, start):
    n = len(matrix)
    distances = [-1] * n  
    distances[start] = 0
    queue = deque([start])
    
    while queue:
        current = queue.popleft()
        
        for neighbor in range(n):
            if matrix[current][neighbor] == 1 and distances[neighbor] == -1:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)
    
    return distances

def bfs_distance_2(adj_list, start):
    n = len(adj_list)
    distances = [-1] * n  
    distances[start] = 0
    queue = deque([start])
    


    while queue:
        current = queue.popleft()
        
        for neighbor in adj_list[current]:
            if distances[neighbor] == -1:  
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)
    
    return distances

def dfs_distance_1(matrix, start):
    n = len(matrix)
    distances = [-1] * n  
    distances[start] = 0
    stack = Stack()

    stack.push(start)
    
    while not stack.is_empty():
        current = stack.pop()
        
        for neighbor in range(n):
            if distances[neighbor] == -1 and matrix[current][neighbor] == 1:  # если вершина еще не посещена
                distances[neighbor] = distances[current] + 1
                stack.push(neighbor)
    
    return distances


def dfs_distance_2(adj_list, start):
    n = len(adj_list)
    distances = [-1] * n  
    distances[start] = 0
    stack = Stack()

    stack.push(start)
    
    while not stack.is_empty():
        current = stack.pop()
        
        for neighbor in adj_list[current]:
            if distances[neighbor] == -1:  # если вершина еще не посещена
                distances[neighbor] = distances[current] + 1
                stack.push(neighbor)
    
    return distances

def dfs_distance_recursive(adj_list, start):
    n = len(adj_list)
    distances = [-1] * n
    
    def dfs(current, dist):
        distances[current] = dist
        for neighbor in adj_list[current]:
            if distances[neighbor] == -1:
                dfs(neighbor, dist + 1)
    
    dfs(start, 0)
    return distances

def main(size):

    # Генерируем граф
    # sys.setrecursionlimit(size*2)
    G = generator_smezh(size)
    adj_list = matrix_to_adj_list(G)
    
    # print("\nСписок смежности:")
    # for i, neighbors in enumerate(adj_list):
    #     print(f"Вершина {i}: {neighbors}")
    
    # end =  int(input("Введите конечную вершину: "))
    
    # path1, rast_1 = bfs_1(matrix, start, end)
    # print(f"по матрице смежности: {path1}")
    
    # path2, rast_2 = bfs_2(adj_list, start, end)
    # print(f"по списку смежности: {path2}")
    matrix_1 = [[0 for _ in range(len(G))] for _ in range(len(G))]


    start_1 = time.time()
    for i in range(len(G)):
        matrix_1[i] = bfs_distance_1(G, i)
        # print(f"\nРасстояния от вершины в ширину {start}: {distances}")
    end_1 = time.time()
    diff_1 = end_1 - start_1

    # print(f"{np.array(matrix_1)}\n")


    matrix_1 = [[0 for _ in range(len(G))] for _ in range(len(G))]
    start_2 = time.time()
    for i in range(len(G)):
        matrix_1[i] = bfs_distance_2(adj_list, i)
    end_2= time.time()
    diff_2 = end_2 - start_2

    # print(f"{np.array(matrix_1)}\n")

    matrix_1 = [[0 for _ in range(len(G))] for _ in range(len(G))]

    start_3 = time.time()
    for i in range(len(G)):
        matrix_1[i] = dfs_distance_1(G, i)
    end_3= time.time()
    diff_3 = end_3 - start_3
    # print(f"{np.array(matrix_1)}\n")

    matrix_1 = [[0 for _ in range(len(G))] for _ in range(len(G))]

    start_4 = time.time()
    for i in range(len(G)):
        matrix_1[i] = bfs_distance_2(adj_list, i)
    end_4= time.time()
    diff_4 = end_4 - start_4
    # print(f"{np.array(matrix_1)}\n")


    print(f"в ширину по матрице смежности:{diff_1}")
    print(f"в ширину по списку смежности:{diff_2}")
    print(f"в глубину по матрице смежности:{diff_3}")
    print(f"в глубину по списку смежности:{diff_4}\n")

    # distances = dfs_distance_recursive(adj_list, start)
    # print(f"\nРасстояния от вершины {start}: {distances}")
    #добавить обход в ширину по матрице + время, в глубину по иатрице + время

def test():
    lst = [100, 200, 300, 500, 1000]
    for i in lst:
        print(f"{i} вершин")
        main(i)


if __name__ == "__main__":
    test()
    #матрица расстояний