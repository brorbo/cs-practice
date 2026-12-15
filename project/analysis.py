from load_data import load
from collections import defaultdict
import numpy as np
import matplotlib.pyplot as plt

test_csv = '''
date,datetime,cash_type,money,coffee_name
2025-02-08,2025-02-08 10:15:00,card,30.0,Latte
2025-02-08,2025-02-08 10:30:00,cash,25.0,Americano
2025-02-08,2025-02-08 11:15:00,card,30.0,Latte
2025-02-08,2025-02-08 11:45:00,card,35.0,Cappuccino
2025-02-08,2025-02-08 12:10:00,cash,25.0,Americano
2025-02-08,2025-02-08 12:20:00,card,30.0,Latte
2025-02-08,2025-02-08 12:40:00,cash,30.0,Latte
2025-02-08,2025-02-08 13:05:00,card,35.0,Cappuccino
'''

with open('data.csv', encoding='utf-8') as file:
    data = load(file.read())    

keys = [i for i in data[0]]
sm_cash_drinks = defaultdict(float)
mon03_cash = 0
card_vs_cash = [[0, 'card'], [0, 'cash']]
hour_n_drinks = {i: defaultdict(int) for i in range(0, 24)}
taxes = []
day_min = [[], []]

for string in data:
    sm_cash_drinks[string[keys[-1]]] += float(string[keys[3]])
    if string[keys[0]].split('-')[1] == '03':
        mon03_cash += float(string[keys[3]])
    if string[keys[2]] == 'card': card_vs_cash[0][0] += 1
    else: card_vs_cash[1][0] += 1
    hour_n_drinks[int(string[keys[1]].\
                  split()[1].split(':')[0])][string[keys[-1]]] += 1
    taxes += [string[keys[3]]]
    day_min[0] += [int(string[keys[0]].split('-')[2])]
    day_min[1] += [int(string[keys[1]].split()[1].split(':')[0])*60 + \
                   int(string[keys[1]].split()[1].split(':')[1])]


res = max(hour_n_drinks, \
          key = lambda x: sum(hour_n_drinks[x][i] for i in hour_n_drinks[x]))
poss = [
    len(data), 
    sum(sm_cash_drinks[i] for i in sm_cash_drinks),
    max(sm_cash_drinks, key = lambda x: sm_cash_drinks[x]),
    mon03_cash,
    max(card_vs_cash),
    sum(sm_cash_drinks[i] for i in sm_cash_drinks) / len(data),
    [res, max(hour_n_drinks[res], key = lambda x: hour_n_drinks[res][x])]
    ]


ans_text = f'''
Строк в файле: {poss[0]}
Общая выручка:  {poss[1]}
Самый доходный напиток: {poss[2]}
Выручка в марте: {poss[3]}
В честной схватке налички и карты победила {'карта' if poss[4][1] == 'card' else 'наличка'} с {poss[4][0]} оплатами!!! поздравим победителя
Средний чек: {poss[5]}

Ответ на исследовательский вопрос:
чаще всего заказы берут в {poss[-1][0]} часов. самый популярный в этот час напиток - {poss[-1][1]}
'''

with open('results/answers.txt', 'w', encoding="utf-8") as answers:
    answers.write(ans_text)


#________________________________________________________________________#
#                                 numpy                                  #

values = np.array([float(string['money']) for string in data])
##print(values.shape)

##print(values.mean(), values.max())

above_average = values[values > values.mean()]
##print(len(above_average))
                                # сколько значений выше среднего

table = np.array([
                  [x, sum(hour_n_drinks[x][i] for i in hour_n_drinks[x])]
                  for x in hour_n_drinks
                  ])
# часы и их общее кол во заказов
##print(table.shape)
##print(table[:3, :2])


#________________________________________________________________________#
#                               matpolib                                 #


##fig, ax = plt.subplots(figsize=(12, 6))
##ax.bar(
##    [i for i in sm_cash_drinks],
##    [sm_cash_drinks[i] for i in sm_cash_drinks]
##)
##ax.set_title("Выручка по напиткам")
##ax.set_xlabel("Категория")
##ax.set_ylabel("Выручка, $")
##ax.tick_params(axis='x', labelrotation=60)
##
##fig.savefig("charts/by_category.png", dpi=160, bbox_inches="tight")
##

##fig, ax = plt.subplots(figsize=(12, 6))
##ax.plot(
##    [i for i in hour_n_drinks],
##    [sum(hour_n_drinks[x][i] for i in hour_n_drinks[x]) for x in hour_n_drinks]
##    )
##ax.set_title("Суммарная вырочка по часам")
##ax.set_xlabel("Час")
##ax.set_ylabel("Суммарная выручка, $")
##fig.savefig("charts/summ_by_hours.png", dpi=160, bbox_inches="tight")
##

##fig, ax = plt.subplots()
##ax.hist(taxes)
##ax.set_title("Чеки заказов")
##ax.set_xlabel("Количество заказов")
##ax.set_ylabel("Сумма, $")
##
##fig.savefig("charts/price_distribution_.png", dpi=160, bbox_inches="tight")


fig, ax = plt.subplots()
ax.scatter(day_min[0], day_min[1], s = 5)
ax.set_title("Заказы по дню/минуте")
ax.set_xlabel("День")
ax.set_ylabel("Минута")


fig.savefig("charts/purchases_by_minute.png", dpi=160, bbox_inches="tight")

