# # Общая часть задания
# # Задание 1 (делала с Петровым)
# # import os 
# # Privetstvie=os.environ['Privetstvie']
# # print(Privetstvie)
# # import os 
# # S1_petrov=os.environ['S1_petrov']
# # print(S1_petrov)
# # import os 
# # S2_petrov=os.environ['S2_petrov']
# # print(S2_petrov)
# # import os 
# # S3_petrov=os.environ['S3_petrov']
# # print(S3_petrov)

# # Задание 2 (Изменение исходных данных на данные варианта 2: проверила Хицкова)
# # Задание 4 (Вопрос-ответ: вопросы от Петрова, ответы от Шинкаренко)
# # Задание 7 (Изменение исходных данных на данные варианта 4)
# from sympy import *
# k, T, C, L = symbols('k C T L')

# # 1. Контейнер расчёта амортизационных отчислений и остаточной стоимости двумя способами 
# # 1.1 Линейный способ
# C_ost=40000 #изменено значение остаточной стоимости, корректно, 5
# Am_lst=[]
# C_ost_lst=[]
# for i in range(10): #изменено количество лет согласно варианту, корректно, 5    
#   Am = (C-L)/T
#   C_ost -= Am.subs({C: 40000, T:10, L:0}) #изменены исходные данные согласно варианту, корректно, 5
#   Am_lst.append(round(Am.subs({C: 40000, T:10, L:0}), 2)) #Вопрос: Что означает цифра 2 в конце строки? Ответ: Округление до 2 знаков после запятой #Ответ ясен, 5
#   C_ost_lst.append(round(C_ost, 2))
# print('Am_lst:', Am_lst)
# print('C_ost_lst:', C_ost_lst)

# # 1.2 Способ уменьшаемого остатка 
# Aj=0
# C_ost=40000 #изменено значение остаточной стоимости, корректно, 5
# Am_lst_2=[]
# C_ost_lst_2=[]
# for i in range(10): #изменено количество лет согласно варианту, корректно, 5  ##Вопрос: Что означает 9 в контексте диапазона? Ответ: количество лет #Ответ ясен, 5
#   Am = k * 1/T * (C-Aj)
#   C_ost -= Am.subs({C: 40000, T:10, k:2}) #изменено корректно, 5
#   Am_lst_2.append(round(Am.subs({C: 40000, T:10, k:2}), 2))
#   Aj += Am
#   C_ost_lst_2.append(round(C_ost, 2))
# print('Am_lst_2:', Am_lst_2)
# print('C_ost_lst_2:', C_ost_lst_2)
# print(" ")
# print("Таблица с результатами линейного метода")
# print(" ")

# # 2. Контейнер табличного представления результатов
# import pandas as pd #Вопрос: Для чего нужна данная библиотека? Ответ: Для создания таблиц #Ответ ясен, 5
# Y = range(1, 11) # годы эксплуатации #изменено корректно, 5
# table1 = list(zip(Y, C_ost_lst, Am_lst)) # Объединяем данные в таблицу
# table2 = list(zip(Y, C_ost_lst_2, Am_lst_2)) # Объединяем данные в таблицу
# tfame = pd.DataFrame(table1, columns = ['Y', 'C_ost_lst', 'Am_lst'])
# tfame2 = pd.DataFrame(table2, columns = ['Y', 'C_ost_lst_2', 'Am_lst_2'])
# print(tfame)
# print(" ")
# print("Таблица с результатами метода уменьшаемого остатка")
# print(tfame2)

# # 3. Контейнер визуализации результатов
# import numpy as np
# import matplotlib.pyplot as plt
# # 3.1 График изменения остаточной стоимости по годам
# plt.clf() 
# plt.plot(tfame['Y'], tfame['C_ost_lst'], label='Am') # линейный метод
# plt.savefig('chart7.png')
# plt.clf() # очищаем перед построением нового графика
# plt.plot(tfame2['Y'], tfame2['C_ost_lst_2'], label='Am_2') # ускоренный метод
# plt.savefig('chart8.png')
# # 3.2 Круговая диаграмма для линейного метода
# vals = Am_lst
# labels = [f"{x} год" for x in range(1, 11)] # подписи для годов #изменено корректно, 5
# explode = (0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15) # отступ каждого куска от центра
# fig, ax = plt.subplots()
# ax.pie(vals, labels=labels, autopct='%1.1f%%', shadow=True, explode=explode, wedgeprops={'lw':0.5, 'ls':'--','edgecolor':"white"}, rotatelabels=True)
# ax.axis("equal")
# plt.savefig('chart9.png')
# # 3.3 Круговая диаграмма для ускоренного метода
# vals = Am_lst_2
# labels = [f"{x} год" for x in range(1, 11)] #изменено корректно, 5
# explode = (0.15, 0.1, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05)
# fig, ax = plt.subplots()
# ax.pie(vals, labels=labels, autopct='%1.1f%%', shadow=True, explode=explode, wedgeprops={'lw':0.5, 'ls':'--','edgecolor':"k"}, rotatelabels=True)
# ax.axis("equal")
# plt.savefig('chart10.png')
# # 3.4 Столбчатые диаграммы (гистограммы), показывающие изменение амортизационных отчислений по годам
# table1 = list(zip(Y, Am_lst))
# table2 = list(zip(Y, Am_lst_2))
# tfame = pd.DataFrame(table1, columns = ['Y', 'Am_lst'])
# tfame2 = pd.DataFrame(table2, columns = ['Y', 'Am_lst_2'])
# plt.clf() # очищаем перед построением нового графика
# plt.bar(tfame['Y'], tfame['Am_lst']) #Вопрос:какая диаграмма строится? Ответ: Столбчатая диаграмма для линейного метода #Ответ ясен, 5
# plt.savefig('chart11.jpeg')
# plt.clf() # очищаем перед построением нового графика
# plt.bar(tfame2['Y'], tfame2['Am_lst_2']) # столбчатая диаграмма для ускоренного метода
# plt.savefig('chart12.jpeg')
# # 5.5 Анализ данных с использованием numpy
# print(f"\nАнализ:")
# print(f"Линейный метод - макс: {np.max(Am_lst)} руб., мин: {np.min(Am_lst)} руб.")
# print(f"Способ уменьшаемого остатка - макс: {np.max(Am_lst_2)} руб., мин: {np.min(Am_lst_2)} руб.")





# Индивидуальная часть задания
# Контейнер выявления аномальных или несанкционированных обращений к данным виртуальных машин
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import random
import math
from datetime import datetime, timedelta

Base_frequency_per_second = 1      # норма: 1 запрос в секунду
Minor_overhead_percent = 20        # 20% сверх нормы считается небольшим превышением
Critical_threshold = math.ceil(Base_frequency_per_second * (1 + Minor_overhead_percent / 100)) # порог критического превышения (округление вверх)

Temporary_block_seconds = 600       # блокировка на 600 секунд при критической аномалии

 # Легитимные пользователи
users = ['Геолог', 'Петрофизик', 'Инженер-разработчик', 'Оператор', 'Аудитор']

# Виртуальные машины с данными
vms = [
    'Геологическая модель (RMS)',
    'Симуляция резервуара (Tempest)',
    'Телеметрия скважин (OpsLink)',
    'Корпоративная БД (Epos)'
]

# Политика доступа
policy = {
    'Геолог':                {'Геологическая модель (RMS)': 'readwrite', 'Симуляция резервуара (Tempest)': 'read', 'Телеметрия скважин (OpsLink)': None, 'Корпоративная БД (Epos)': None},
    'Петрофизик':            {'Геологическая модель (RMS)': 'read',    'Симуляция резервуара (Tempest)': 'readwrite', 'Телеметрия скважин (OpsLink)': None, 'Корпоративная БД (Epos)': 'read'},
    'Инженер-разработчик':   {'Геологическая модель (RMS)': 'readwrite', 'Симуляция резервуара (Tempest)': 'readwrite', 'Телеметрия скважин (OpsLink)': 'read', 'Корпоративная БД (Epos)': 'readwrite'},
    'Оператор':              {'Геологическая модель (RMS)': None,       'Симуляция резервуара (Tempest)': None,       'Телеметрия скважин (OpsLink)': 'read', 'Корпоративная БД (Epos)': None},
    'Аудитор':               {'Геологическая модель (RMS)': 'read',    'Симуляция резервуара (Tempest)': 'read',    'Телеметрия скважин (OpsLink)': 'read', 'Корпоративная БД (Epos)': 'read'}
}

def check_policy(user, vm, action):
    """Проверка доступа по политике"""
    rights = policy.get(user, {}).get(vm)
    if rights is None:
        return False, "Нет доступа к этим данным"
    if action == 'read' and rights in ('read', 'readwrite'):
        return True, "Разрешено чтение"
    if action == 'write' and rights == 'readwrite':
        return True, "Разрешена запись"
    return False, f"Операция '{action}' не разрешена"

print("=" * 70)
print("Расчёт: генерация событий доступа")
print("=" * 70)

start_time = datetime.now() - timedelta(minutes=5) # имитация накопленных логов за последние 5 минут работы системы
events = []

# ---------------------------------------------------------------------------
# Генерация событий доступа  
for i in range(5): # генерация 5 случайных событий от злоумышленника.
    timestamp = start_time + timedelta(seconds=random.randint(0, 300))
    vm = random.choice(vms)
    action = random.choice(['read', 'write'])
    events.append({
        'timestamp': timestamp,
        'user': 'Злоумышленник',
        'vm': vm,
        'action': action,
        'policy_allowed': False,
        'policy_reason': "Пользователь не найден в системе"
    })


timestamp = start_time + timedelta(seconds=random.randint(30, 90))
events.append({
    'timestamp': timestamp,
    'user': 'Оператор',
    'vm': 'Телеметрия скважин (OpsLink)',
    'action': 'write',
    'policy_allowed': False,
    'policy_reason': "Оператор имеет право только на чтение телеметрии"
})

timestamp = start_time + timedelta(seconds=random.randint(100, 150))
events.append({
    'timestamp': timestamp,
    'user': 'Геолог',
    'vm': 'Корпоративная БД (Epos)',
    'action': 'read',
    'policy_allowed': False,
    'policy_reason': "Геолог не имеет права доступа к БД"
})

timestamp = start_time + timedelta(seconds=random.randint(160, 200))
events.append({
    'timestamp': timestamp,
    'user': 'Аудитор',
    'vm': 'Геологическая модель (RMS)',
    'action': 'write',
    'policy_allowed': False,
    'policy_reason': "Аудитор имеет право только на чтение"
})

small_attack_time = start_time + timedelta(seconds=220)
for i in range(4):
    timestamp = small_attack_time + timedelta(milliseconds=random.randint(0, 1000))
    vm = random.choice(['Геологическая модель (RMS)', 'Симуляция резервуара (Tempest)'])
    action = random.choice(['read', 'write'])
    allowed, reason = check_policy('Геолог', vm, action)
    events.append({
        'timestamp': timestamp,
        'user': 'Геолог',
        'vm': vm,
        'action': action,
        'policy_allowed': allowed,
        'policy_reason': reason
    })

attack_time = start_time + timedelta(seconds=260)
for i in range(25):
    timestamp = attack_time + timedelta(milliseconds=random.randint(0, 1000))
    vm = random.choice(['Геологическая модель (RMS)', 'Симуляция резервуара (Tempest)'])
    action = random.choice(['read', 'write'])
    allowed, reason = check_policy('Инженер-разработчик', vm, action)
    events.append({
        'timestamp': timestamp,
        'user': 'Инженер-разработчик',
        'vm': vm,
        'action': action,
        'policy_allowed': allowed,
        'policy_reason': reason
    })

for i in range(100):
    timestamp = start_time + timedelta(seconds=random.randint(0, 300))
    user = random.choice(['Геолог', 'Петрофизик', 'Инженер-разработчик', 'Оператор', 'Аудитор'])
    available_vms = [vm for vm in vms if policy.get(user, {}).get(vm) is not None]
    if not available_vms:
        available_vms = vms
    vm = random.choice(available_vms)
    rights = policy.get(user, {}).get(vm)
    if rights == 'readwrite':
        action = random.choice(['read', 'write'])
    elif rights in ('read', None):
        action = 'read'
    else:
        action = 'read'

    allowed, reason = check_policy(user, vm, action)
    events.append({
        'timestamp': timestamp,
        'user': user,
        'vm': vm,
        'action': action,
        'policy_allowed': allowed,
        'policy_reason': reason
    })
# ---------------------------------------------------------------------------
# Сортируем по времени
events.sort(key=lambda x: x['timestamp'])
df = pd.DataFrame(events)
df['time_str'] = df['timestamp'].dt.strftime('%H:%M:%S.%f')[:-3]

# Детекция аномальной частоты 
df['is_frequency_anomaly'] = False
df['requests_per_second'] = 0
df['is_critical_anomaly'] = False

blocked_users_vm = {}  

for idx, row in df.iterrows():
    t = row['timestamp']
    user = row['user']
    vm = row['vm']

    if user == 'Злоумышленник':
        continue

    # Проверяем временную блокировку
    key = (user, vm)
    if key in blocked_users_vm and t < blocked_users_vm[key]:
        df.at[idx, 'final_allowed'] = False
        df.at[idx, 'final_reason'] = f"Временная блокировка (до {blocked_users_vm[key].strftime('%H:%M:%S')})"
        df.at[idx, 'is_frequency_anomaly'] = True
        df.at[idx, 'is_critical_anomaly'] = True
        continue

    # Считаем количество запросов за последнюю секунду
    mask = (df['timestamp'] >= t - timedelta(seconds=1)) & (df['timestamp'] <= t) & (df['user'] == user) & (df['vm'] == vm)
    count = mask.sum()
    df.at[idx, 'requests_per_second'] = count

    if count > Base_frequency_per_second:
        is_critical = count > Critical_threshold

        df.at[idx, 'final_allowed'] = False
        df.at[idx, 'is_frequency_anomaly'] = True
        df.at[idx, 'is_critical_anomaly'] = is_critical

        if is_critical:
            df.at[idx, 'final_reason'] = f"Критическое превышение частоты ({count} > {Critical_threshold:.0f} запросов/сек)"
            blocked_users_vm[key] = t + timedelta(seconds=Temporary_block_seconds)
        else:
            df.at[idx, 'final_reason'] = f"Превышение частоты ({count} запросов/сек)"
    else:
        df.at[idx, 'final_allowed'] = df.at[idx, 'policy_allowed']
        df.at[idx, 'final_reason'] = df.at[idx, 'policy_reason']

# Статистика
total_events = len(df) # Всего событий
final_allowed = df['final_allowed'].sum() # разрешено
final_denied = total_events - final_allowed # запрещено
anomaly_events = df['is_frequency_anomaly'].sum() # заблокировано из-за превышения допустимой частоты
critical_anomaly_events = df['is_critical_anomaly'].sum() # число критических (с временной блокировкой)

attacker_events = df[df['user'] == 'Злоумышленник']
attacker_count = len(attacker_events)
attacker_by_vm = attacker_events.groupby('vm').size().to_dict()

print(f"\nВсего событий: {total_events}")
print(f"Разрешено: {final_allowed}")
print(f"Запрещено: {final_denied}")
print(f"Из них заблокировано из-за превышения частоты: {anomaly_events}")
print(f"Критические аномалии (с временной блокировкой): {critical_anomaly_events}")

print(f"\n--- Нелегитимный пользователь (Злоумышленник) ---")
print(f"Всего попыток доступа: {attacker_count}")
if attacker_by_vm:
    print("Попытки доступа к данным:")
    for vm, count in attacker_by_vm.items():
        print(f"  - {vm}: {count} раз")

# Статистика по легитимным пользователям
df_legit = df[df['user'] != 'Злоумышленник']
user_stats = df_legit.groupby(['user', 'final_allowed']).size().unstack(fill_value=0)
user_stats.columns = ['Запрещено', 'Разрешено']
user_stats['Всего'] = user_stats['Запрещено'] + user_stats['Разрешено']
user_stats = user_stats[['Разрешено', 'Запрещено', 'Всего']]

critical_by_user = df_legit[df_legit['is_critical_anomaly']].groupby('user').size()
user_stats['Критических аномалий'] = critical_by_user.reindex(user_stats.index, fill_value=0)

# Статистика по виртуальным машинам
vm_stats = df_legit.groupby(['vm', 'final_allowed']).size().unstack(fill_value=0)
vm_stats.columns = ['Запрещено', 'Разрешено']
vm_stats['Всего'] = vm_stats['Запрещено'] + vm_stats['Разрешено']
vm_stats = vm_stats[['Разрешено', 'Запрещено', 'Всего']]

# Контейнер табличного представления
print("\n" + "=" * 70)
print("Табличное представление (легитимные пользователи)")
print("=" * 70)

print("\nСтатистика по пользователям:")
print(user_stats.to_string())

print("\nСтатистика по виртуальным машинам:")
print(vm_stats.to_string())

# Контейнер визуализации
# Столбчатая диаграмма по пользователям
if not user_stats.empty:
    plt.figure()
    x = np.arange(len(user_stats.index))
    width = 0.35
    allowed_vals = user_stats['Разрешено'].tolist()
    denied_vals = user_stats['Запрещено'].tolist()

    plt.bar(x - width/2, allowed_vals, width, label='Разрешено', color='#4CAF50')
    plt.bar(x + width/2, denied_vals, width, label='Запрещено', color='#f44336')

    plt.xlabel('Пользователь')
    plt.ylabel('Количество операций')
    plt.title('Доступ к данным по пользователям')
    plt.xticks(x, user_stats.index, rotation=45, ha='right')
    plt.legend()
    plt.tight_layout()
    plt.savefig('chart_2.png', dpi=150)

# Динамика событий по времени (
df_time = df_legit.copy()
if not df_time.empty:
    df_time['time_sec'] = df_time['timestamp'].dt.floor('s')
    timeline_allowed = df_time[df_time['final_allowed'] == True].groupby('time_sec').size()
    timeline_denied = df_time[df_time['final_allowed'] == False].groupby('time_sec').size()
    plt.figure(figsize=(12, 5))
    if not timeline_allowed.empty:
        plt.plot(timeline_allowed.index, timeline_allowed.values, 'g-', label='Разрешено', linewidth=2)
    if not timeline_denied.empty:
        plt.plot(timeline_denied.index, timeline_denied.values, 'r-', label='Запрещено', linewidth=2)
    plt.xlabel('Время')
    plt.ylabel('Количество событий')
    plt.title('Динамика обращений к данным по времени')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('chart_3.png', dpi=150)
    plt.close()
