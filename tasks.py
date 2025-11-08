# Задача 1: Сумма и среднее для смешанных значений
def task1():
    n = int(input().strip())
    tokens = input().split()
    
    total = 0
    for token in tokens:
        if token == 'True':
            total += 1
        elif token == 'False':
            total += 0
        else:
            total += float(token)
    
    average = total / n if n > 0 else 0
    print(f"{total} {average:.6f}")

# Задача 2: Форматирование ФИО
def format_name(last, first, middle=None):
    if middle:
        return f"{last} {first[0]}.{middle[0]}."
    else:
        return f"{last} {first}"

def task2():
    m = int(input().strip())
    for _ in range(m):
        line = input().strip().split()
        if len(line) == 3:
            last, first, middle = line
            print(format_name(last, first, middle))
        else:
            last, first = line
            print(format_name(last, first))

# Задача 3: Разворот подстроки по срезу
def task3():
    s = input().strip()
    i, j = map(int, input().split())
    
    # Нормализация индексов для среза Python
    i = max(0, min(i, len(s)))
    j = max(0, min(j, len(s)))
    
    # Разворачиваем подстроку и собираем новую строку
    result = s[:i] + s[i:j][::-1] + s[j:]
    print(result)

# Задача 4: Объединение списков без дубликатов
def task4():
    n = int(input().strip())
    list1 = list(map(int, input().split()))
    m = int(input().strip())
    list2 = list(map(int, input().split()))
    
    # Используем множество для отслеживания уникальных элементов
    seen = set()
    result = []
    
    # Сначала добавляем элементы из первого списка
    for num in list1:
        if num not in seen:
            result.append(num)
            seen.add(num)
    
    # Затем добавляем элементы из второго списка
    for num in list2:
        if num not in seen:
            result.append(num)
            seen.add(num)
    
    print(' '.join(map(str, result)))

# Задача 5: Длина неубывающего фрагмента
def task5():
    n = int(input().strip())
    if n == 0:
        print(0)
        return
    
    numbers = list(map(int, input().split()))
    
    max_length = 1
    current_length = 1
    
    for i in range(1, n):
        if numbers[i] >= numbers[i-1]:
            current_length += 1
            max_length = max(max_length, current_length)
        else:
            current_length = 1
    
    print(max_length)

# Основная программа
def main():
    print("Выберите задачу для выполнения:")
    print("1 - Сумма и среднее для смешанных значений")
    print("2 - Форматирование ФИО")
    print("3 - Разворот подстроки по срезу")
    print("4 - Объединение списков без дубликатов")
    print("5 - Длина неубывающего фрагмента")
    print("0 - Выход")
    
    while True:
        try:
            choice = input("\nВведите номер задачи (1-5) или 0 для выхода: ")
            if choice == '0':
                break
            elif choice == '1':
                print("\n=== Задача 1 ===")
                task1()
            elif choice == '2':
                print("\n=== Задача 2 ===")
                task2()
            elif choice == '3':
                print("\n=== Задача 3 ===")
                task3()
            elif choice == '4':
                print("\n=== Задача 4 ===")
                task4()
            elif choice == '5':
                print("\n=== Задача 5 ===")
                task5()
            else:
                print("Неверный выбор. Попробуйте снова.")
        except Exception as e:
            print(f"Произошла ошибка: {e}")

if __name__ == "__main__":
    main()