aboncount = int(input("Скільки у вас абонентів? : "))
aboncountdict = {}
for abon in range(aboncount):
    aboncountdict[f'user{abon + 1}'] = {'Ім\'я': input(f"Введіть ім'я абонента {abon + 1}: "),
                                    'Вік': input(f"Введіть вік абонента {abon + 1}: "),
                                    'Телефон': input(f"Введіть телефон абонента {abon + 1}: "),
                                    'Тариф': input(f"Введіть тариф абонента {abon + 1}: ")
                                    }
print('\n\n\n')
for key, value in aboncountdict.items():
    name = value['Ім\'я']
    age = value['Вік']
    telephone = value['Телефон']
    tariff = value['Тариф']
    print('__________________________________________________')
    print('Вітаю вас ВЕЛЬМИШАНОВНИЙ')
    print('Ось ваш список обонентів')
    print(f'Абонент {key}')
    print(f'Ім\'я: {name}')
    print(f'Вік: {age}')
    print(f'Телефон: {telephone}')
    print(f'Тариф: {tariff}')
    print('__________________________________________________')