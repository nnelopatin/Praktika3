# main.py
from functions import deadline_score
from functions import late_list

#print(deadline_score("01.09.2020", "02.09.2020"))  # ожидаемо 5
#print(deadline_score("03.09.2020", "02.09.2020"))  # ожидаемо 4
#print(deadline_score("31.12.2020", "02.09.2020"))  # ожидаемо 0

print(deadline_score("03.09.2020", "02.09.2020"))  # Пример 1
print(deadline_score("20.09.2020", "05.09.2020"))  # Пример 2


#print(late_list({"Иванов": "03.09.2020", "Петров": "01.09.2020"}, "02.09.2020")) # ожидаемо ['Иванов']


print(late_list({"Смирнов": "10.09.2020", "Егоров": "01.09.2020", "Антонов": "08.09.2020"}, "05.09.2020"))  # Пример 1
