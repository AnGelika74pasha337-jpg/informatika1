list_players = ["Маша", "Петя", "Саша", "Оля", "Кирилл", "Коля"]
middle_index = len(list_players) // 2 #вычисление индекса середины списка
first_team = list_players[:middle_index] #присваиваем первой команде первую половину списка
second_team = list_players[middle_index:] #присваиваем второй команде вторую половину списка
print(first_team) #вводим содержимое списка
print(second_team) #вводим содержимое списка
