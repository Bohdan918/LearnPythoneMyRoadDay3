
abonents = {
    "user1": {
        "Ім'я": "Богдан",
        "Вік": 18,
        "Телефон": "0971111111",
        "Тариф": "Безлім"
    },

    "user2": {
        "Ім'я": "Іван",
        "Вік": 25,
        "Телефон": "0502222222",
        "Тариф": "Стандарт"
    },

    "user3": {
        "Ім'я": "Олег",
        "Вік": 30,
        "Телефон": "0633333333",
        "Тариф": "Преміум"
    }
}
diya = input("Виберіть по чому хочете шукати(Ім\'я, Вік, Телефон, Тариф): ")
if diya == 'Ім\'я':
    search_name = input("Введіть ім'я абонента для пошуку: ")
    for key, value in abonents.items():
        if value['Ім\'я'] == search_name:
            print(f"Абонент знайдений: {key} - {value}")
            break
    else:
        print("Абонент не знайдений.")
elif diya == 'Вік':
    search_age = input("Введіть вік абонента для пошуку: ")
    for key, value in abonents.items():
        if value['Вік'] == int(search_age):
            print(f"Абонент знайдений: {key} - {value}")
            break
elif diya == 'Телефон':
    search_phone = input("Введіть телефон абонента для пошуку: ")
    for key, value in abonents.items():
        if value['Телефон'] == search_phone:
            print(f"Абонент знайдений: {key} - {value}")
            break
elif diya == 'Тариф':
    search_tariff = input("Введіть тариф абонента для пошуку: ")
    for key, value in abonents.items():
        if value['Тариф'] == search_tariff:
            print(f"Абонент знайдений: {key} - {value}")
            break
else:
    print("Невірний вибір категорії для пошуку.")
    print("Ти точно нічого не куриш заборонене?")