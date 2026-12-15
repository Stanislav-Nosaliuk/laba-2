users = {
    "ivan": {"password": "123", "grades": [10, 8, 3, 12, 6, 4]},
    "olena": {"password": "456", "grades": [7, 9, 11, 5, 8]},
    "max": {"password": "789", "grades": [2, 4, 6, 3, 1, 9]},
    "sofia": {"password": "000", "grades": [12, 11, 10, 9, 8]},
}

login = input("Введіть логін: ")
password = input("Введіть пароль: ")

if login in users and users[login]["password"] == password:
    grades = users[login]["grades"]

    good = 0
    bad = 0

    for g in grades:
        if 5 <= g <= 12:
            good += 1
        elif 1 <= g <= 4:
            bad += 1

    print("Всі оцінки:", grades)
    print("Задовільно (5-12):", good)
    print("Незадовільно (1-4):", bad)
else:
    print("Невірний логін або пароль!")
