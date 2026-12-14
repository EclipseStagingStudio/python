countries = ["Belarusian", "Amerikan", "Kazachstan", "China"]
print(countries)
print(sorted(countries))
print(countries)
print(sorted(countries, reverse=True))  # сначало список , потом реверс
print(countries)
countries.reverse()
print(countries)
countries.reverse()
print(countries)
countries.sort()
print(countries)
countries.sort(reverse=True)
print(countries)
print(len(countries))  # len выводит начиная с первого элемента, тоесть 0 нет!
# 3.10
friends = [
    "Anton",
    "Dasha",
    "Nekit",
    "Lisa",
]  # примечание пробел стоит раньше других символов в алфавите
print(friends)
print(len(friends))
print(sorted(friends))
print(friends)
print(sorted(friends, reverse=True))
print(friends)
friends.sort()  # скобки ставить обязательно!
print(friends)
del friends[2]
print(friends)
friends.append("Den")
print(friends)
friends.remove("Dasha")
print(friends)
name = friends.pop(0)
print(f"{name}, приглашаю тебя на свой др!")
friends.insert(
    -1, "Sasha"
)  # говорит вставь саша перед указаным элоементом если нужно в конец, (2)
print(friends)
