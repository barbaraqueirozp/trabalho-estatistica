import numpy as np
import time
import matplotlib.pyplot as plt

# Funções de ordenação
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    sorted_arr = []
    i = j = 0
    len_left, len_right = len(left), len(right)
    
    # Otimizado: usa índices em vez de pop(0) que reconstrói a lista a cada ciclo
    while i < len_left and j < len_right:
        if left[i] < right[j]:
            sorted_arr.append(left[i])
            i += 1
        else:
            sorted_arr.append(right[j])
            j += 1
            
    # Adiciona os elementos restantes de forma eficiente
    sorted_arr.extend(left[i:])
    sorted_arr.extend(right[j:])
    return sorted_arr

# Geração de Dados
num_entries = 10000
data_np = np.random.randint(0, 100000, num_entries)

# Coleta (Amostragem)
quick_sort_times = []
merge_sort_times = []

for _ in range(30):
    # Otimizado: converte uma vez e cria cópias de listas nativas do Python
    data_list = data_np.tolist()

    start = time.time()
    quick_sort(data_list.copy())
    quick_sort_times.append((time.time() - start) * 1000)  # milissegundos

    start = time.time()
    merge_sort(data_list.copy())
    merge_sort_times.append((time.time() - start) * 1000)  # milissegundos

# Análise Descritiva
quick_mean = np.mean(quick_sort_times)
quick_std = np.std(quick_sort_times)

merge_mean = np.mean(merge_sort_times)
merge_std = np.std(merge_sort_times)

print(f'Quick Sort - Média: {quick_mean:.2f} ms, Desvio Padrão: {quick_std:.2f} ms')
print(f'Merge Sort - Média: {merge_mean:.2f} ms, Desvio Padrão: {merge_std:.2f} ms')

# Criando um Boxplot
plt.boxplot([quick_sort_times, merge_sort_times], labels=['Quick Sort', 'Merge Sort'])
plt.ylabel('Tempo (ms)')
plt.title('Comparação de Algoritmos de Ordenação')
plt.show()
