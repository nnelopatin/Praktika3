# main.py
from functions import deadline_score

print(deadline_score("01.09.2020", "02.09.2020"))  # ожидаемо 5
print(deadline_score("03.09.2020", "02.09.2020"))  # ожидаемо 4
print(deadline_score("31.12.2020", "02.09.2020"))  # ожидаемо 0
