# functions.py
from datetime import datetime

def deadline_score(pass_date: str, deadline_date: str) -> int:
    fmt = "%d.%m.%Y"
    try:
        pass_dt = datetime.strptime(pass_date, fmt)
        deadline_dt = datetime.strptime(deadline_date, fmt)
    except ValueError:
        raise ValueError("Некорректный формат даты (ожидается DD.MM.YYYY)")

    if pass_dt <= deadline_dt:
        return 5

    # количество полных недель просрочки (1-я неделя = -1 балл)
    weeks = (pass_dt - deadline_dt).days // 7 + 1
    score = 5 - weeks
    return max(score, 0)
