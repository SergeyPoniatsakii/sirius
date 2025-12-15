from datetime import datetime
import random

def generate_vosh_login():
    """Генерирует ВОШ-логин в формате v00.000.000"""
    # Генерируем случайные цифры для каждой части
    part1 = str(random.randint(0, 99)).zfill(2)      # 00-99
    part2 = str(random.randint(0, 999)).zfill(3)     # 000-999
    part3 = str(random.randint(0, 999)).zfill(3)     # 000-999
    return f"v{part1}.{part2}.{part3}"

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
test_data_set = {
        "last_name": "Громов",
        "first_name": "Прохор",
        "patronymic": "Владимирович",
        "birth_date": "22.11.2004",
        "email": f"prohor.gromov.{timestamp}@gmail.com",
        "vosh_login": "v99.999.999",
        "phone": "+7 (903) 903-00-33",
        "snils": "93057227703",
        "profession": "Школьник",
        "school_country": "Россия",
        "school_city": "Санкт-Петербург",
        "school_organization": 'Гимназия № 56 "Арбат"',
        "school_school": "Гимназия",
        "school_grade": "10"
    }
