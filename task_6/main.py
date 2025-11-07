# Импортируем модуль random 
import random
# Импортируем combinations из itertools для генерации всех возможных пар 
from itertools import combinations

# Создаём пустой список для хранения 20 элементов, каждый из которых будет содержать список из 4 случайных чисел
list_of_lists = []

# Заполняем список 20 раз случайными списками по 4 целых числа от -10 до 10 
for i in range(20):
    # Генерируем список из 4 случайных целых чисел в диапазоне от -10 до 10
    inner_list = [random.randint(-10, 10) for _ in range(4)]
    # Добавляем этот список в основной список
    list_of_lists.append(inner_list)

# Создаём множество для хранения комбинаций
unique_combinations = set()

# Проходим по каждому из 20 списков
for inner_list in list_of_lists:
    # Преобразуем список в кортеж, отсортировав его, чтобы игнорировать порядок элементов
    sorted_tuple = tuple(sorted(inner_list))
    # Добавляем отсортированный кортеж в множество
    unique_combinations.add(sorted_tuple)

# Преобразуем множество в список
unique_combinations = list(unique_combinations)

# Выводим сообщение о выводе конмбинаций 
print("Уникальные комбинаци:") 
# проходимся по каждому элементу списка
for combo in unique_combinations:
    print(combo) # Выводим все уникальные комбинации

# Запрашиваем у пользователя целое задаанное число для суммы пар
threshold = int(input("\nВведите целое число: "))

# Создаём список для всех чисел 
all_numbers = []
# Проходим по кааждому элементу списка
for inner_list in list_of_lists:
    all_numbers.extend(inner_list)  # Добавляем все элементы этого списка в общий список

# Получаем все возможные пары  
all_pairs = combinations(all_numbers, 2)

# Счётчик пар, сумма которых меньше заданного пользователем значения
count_pairs = 0

# Проходим по всем парам и проверяем их сумму
for pair in all_pairs:
    # Если сумма элементов пары меньше заданного, то увеличиваем счётчик
    if sum(pair) < threshold:
        count_pairs += 1 # Добавляем 1

# Выводим результат 
print(f"Количество пар, сумма которых меньше {threshold}: {count_pairs}")