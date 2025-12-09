# functions.py
from datetime import datetime
# functions.py (дополнение)
from typing import List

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


def late_list(grades: dict, deadline_date: str) -> List[str]:
    fmt = "%d.%m.%Y"
    try:
        deadline_dt = datetime.strptime(deadline_date, fmt)
    except ValueError:
        raise ValueError("Некорректный формат даты (ожидается DD.MM.YYYY)")

    late = []
    for name, pass_date in grades.items():
        try:
            pass_dt = datetime.strptime(pass_date, fmt)
        except ValueError:
            raise ValueError(f"Некорректная дата у студента {name}")

        if pass_dt > deadline_dt:
            late.append(name)

    return sorted(late)
