import numpy as np


# Завдання 1
array = np.array([12, -5, 7, 9, -3, 15])

array = np.append(array, 10)

print("Завдання 1:")
print(array)



# Завдання 2
array2 = np.array([
    [5, 2, 8],
    [1, 7, 4],
    [3, 6, 9]
])

array2 = np.delete(array2, 1, axis=0)

print("\nЗавдання 2:")
print(array2)



# Завдання 3
conversions = np.array([50, 65, 80, 45, 70, 90, 55, 85, 60, 75])

print("\nЗавдання 3:")
print("Початковий масив:", conversions)

median = np.median(conversions)
variance = np.var(conversions)
std = np.std(conversions)

print("Медіана:", median)
print("Дисперсія:", variance)
print("Стандартне відхилення:", std)

random1 = np.random.uniform(0, 100, 10)
random2 = np.random.randint(1, 100, 10)
random3 = np.random.random(10)
random4 = np.random.normal(50, 10, 10)

combined = np.concatenate((conversions, random1, random2, random3, random4))

print("Об'єднаний масив:")
print(combined)

average = np.mean(combined)

print("Середнє значення:", average)

if average > 2000:
    print(" більше за 2000")
else:
    print("не більше за 2000")
