# Задание 1
# Дана переменная, в которой хранится словарь, содержащий гео-метки для каждого пользователя (пример структуры данных приведен ниже). 
# Вам необходимо написать программу, которая выведет на экран множество уникальных гео-меток всех пользователей.

ids = {'user1': [213, 213, 213, 15, 213],
       'user2': [54, 54, 119, 119, 119],
       'user3': [213, 98, 98, 35]}
geo_met = set()
for geo in ids.values():
   geo_met.update(geo)
print(geo_met)

# Задание 2
# Дана переменная, в которой хранится список поисковых запросов пользователя (пример структуры данных приведен ниже, 
# но запросы потенциально могут быть любые). Вам необходимо написать программу, которая выведет на экран распределение 
# количества слов в запросах в требуемом виде.

queries = ['смотреть сериалы онлайн',  
           'новости спорта',          
           'афиша кино',               
           'курс доллара',
           'сериалы этим летом',
           'курс по питону',
           'сериалы про спорт',
           'дата сайенс очень сложный']
word_count_stats = {}
total_queries = len(queries) 
for query in queries:
    words_count = len(query.split())
    word_count_stats[words_count] = word_count_stats.get(words_count, 0) + 1
total_queries = len(queries) 
for word_count_st in sorted(word_count_stats.keys()):
    percentage = (word_count_stats[word_count_st] / total_queries) * 100
    print(f'Поисковых запросов, содержащих {word_count_st} слов(а): {round(percentage, 2)}%')

# Задание 3
# Дана переменная, в которой хранится информация о затратах и доходе рекламных кампаний по различным источникам. 
# Необходимо дополнить исходную структуру показателем ROI, который рассчитаем по формуле: ((revenue / cost) - 1) * 100

# Пример работы программы:

results = {'vk': {'revenue': 103, 'cost': 98},
           'yandex': {'revenue': 179, 'cost': 153},
           'facebook': {'revenue': 103, 'cost': 110},
           'adwords': {'revenue': 35, 'cost': 34},
           'twitter': {'revenue': 11, 'cost': 24},}
for source, data in results.items():
    revenue = data['revenue']
    cost = data['cost']
    roi = ((revenue / cost) - 1) * 100
    data['ROI'] = round(roi, 2)
print(results)

# Задание 4
# Дана переменная, в которой хранится статистика рекламных каналов по объемам продаж 
# (пример структуры данных приведен ниже). Напишите программу, которая возвращает название канала с 
# максимальным объемом продаж.

stats = {'facebook': 55, 
         'yandex': 115,
         'vk': 120,
         'google': 99, 
         'email': 42, 
         'ok': 98}
best_channel = max(stats, key=stats.get)
print(f'Максимальный объем продаж на рекламном канале: {best_channel}')


