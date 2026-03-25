# Задание 1 (делала с Петровым)
# import os 
# Privetstvie=os.environ['Privetstvie']
# print(Privetstvie)
# import os 
# S1_petrov=os.environ['S1_petrov']
# print(S1_petrov)
# import os 
# S2_petrov=os.environ['S2_petrov']
# print(S2_petrov)
# import os 
# S3_petrov=os.environ['S3_petrov']
# print(S3_petrov)

# Здание 2 (Изменение исходных данных на данные варианта 2: проверила Хицкова)
# Здание 3 (Вопрос-ответ: вопросы от Петрова, ответы от Шинкаренко)

from sympy import *
k, T, C, L = symbols('k C T L')

# Индивидуальная часть задания (вариант 6)
# 1. Контейнер расчёта амортизационных отчислений и остаточной стоимости двумя способами 
# 1.1 Линейный способ
C_ost=50000 #изменено корректно
Am_lst=[]
C_ost_lst=[]
for i in range(9): #изменено корректно
  Am = (C-L)/T
  C_ost -= Am.subs({C: 50000, T:9, L:0}) #изменено корректно
  Am_lst.append(round(Am.subs({C: 50000, T:9, L:0}), 2)) #Вопрос: Что означает цифра 2 в конце строки? Ответ: Округление до 2 знаков после запятой #Ответ ясен, 5
  C_ost_lst.append(round(C_ost, 2))
print('Am_lst:', Am_lst)
print('C_ost_lst:', C_ost_lst)

# 1.2 Способ уменьшаемого остатка 
Aj=0
C_ost=50000 #изменено корректно
Am_lst_2=[]
C_ost_lst_2=[]
for i in range(9): #изменено корректно ##Вопрос: Что означает 9 в контексте диапазона? Ответ: количество лет #Ответ ясен, 5
  Am = k * 1/T * (C-Aj)
  C_ost -= Am.subs({C: 50000, T:9, k:2}) #изменено корректно
  Am_lst_2.append(round(Am.subs({C: 50000, T:9, k:2}), 2))
  Aj += Am
  C_ost_lst_2.append(round(C_ost, 2))
print('Am_lst_2:', Am_lst_2)
print('C_ost_lst_2:', C_ost_lst_2)
print(" ")
print("Таблица с результатами линейного метода")
print(" ")

# 2. Контейнер табличного представления результатов
import pandas as pd #Вопрос: Для чего нужна данная библиотека? Ответ: Для создания таблиц #Ответ ясен, 5
Y = range(1, 10) # годы эксплуатации #изменено корректно
table1 = list(zip(Y, C_ost_lst, Am_lst)) # Объединяем данные в таблицу
table2 = list(zip(Y, C_ost_lst_2, Am_lst_2)) # Объединяем данные в таблицу
tfame = pd.DataFrame(table1, columns = ['Y', 'C_ost_lst', 'Am_lst'])
tfame2 = pd.DataFrame(table2, columns = ['Y', 'C_ost_lst_2', 'Am_lst_2'])
print(tfame)
print(" ")
print("Таблица с результатами метода уменьшаемого остатка")
print(tfame2)

# 3. Контейнер визуализации результатов
import numpy as np
import matplotlib.pyplot as plt
# 3.1 График изменения остаточной стоимости по годам
plt.clf() 
plt.plot(tfame['Y'], tfame['C_ost_lst'], label='Am') # линейный метод
plt.savefig('chart7.png')
plt.clf() # очищаем перед построением нового графика
plt.plot(tfame2['Y'], tfame2['C_ost_lst_2'], label='Am_2') # ускоренный метод
plt.savefig('chart8.png')
# 3.2 Круговая диаграмма для линейного метода
vals = Am_lst
labels = [f"{x} год" for x in range(1, 10)] # подписи для годов #изменено корректно
explode = (0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15) # отступ каждого куска от центра
fig, ax = plt.subplots()
ax.pie(vals, labels=labels, autopct='%1.1f%%', shadow=True, explode=explode, wedgeprops={'lw':0.5, 'ls':'--','edgecolor':"white"}, rotatelabels=True)
ax.axis("equal")
plt.savefig('chart9.png')
# 3.3 Круговая диаграмма для ускоренного метода
vals = Am_lst_2
labels = [f"{x} год" for x in range(1, 10)] #изменено корректно
explode = (0.15, 0.1, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05)
fig, ax = plt.subplots()
ax.pie(vals, labels=labels, autopct='%1.1f%%', shadow=True, explode=explode, wedgeprops={'lw':0.5, 'ls':'--','edgecolor':"k"}, rotatelabels=True)
ax.axis("equal")
plt.savefig('chart10.png')
# 3.4 Столбчатые диаграммы (гистограммы), показывающие изменение амортизационных отчислений по годам
table1 = list(zip(Y, Am_lst))
table2 = list(zip(Y, Am_lst_2))
tfame = pd.DataFrame(table1, columns = ['Y', 'Am_lst'])
tfame2 = pd.DataFrame(table2, columns = ['Y', 'Am_lst_2'])
plt.clf() # очищаем перед построением нового графика
plt.bar(tfame['Y'], tfame['Am_lst']) #Вопрос:какая диаграмма строится? Ответ: Столбчатая диаграмма для линейного метода #Ответ ясен, 5
plt.savefig('chart11.jpeg')
plt.clf() # очищаем перед построением нового графика
plt.bar(tfame2['Y'], tfame2['Am_lst_2']) # столбчатая диаграмма для ускоренного метода
plt.savefig('chart12.jpeg')
# 5.5 Анализ данных с использованием numpy
print(f"\nАнализ:")
print(f"Линейный метод - макс: {np.max(Am_lst)} руб., мин: {np.min(Am_lst)} руб.")
print(f"Способ уменьшаемого остатка - макс: {np.max(Am_lst_2)} руб., мин: {np.min(Am_lst_2)} руб.")
