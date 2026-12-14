car = "subaru"  # переменная задана знач. subary
print("Is car =='subaru'? I predict True.")
print(car == "subaru")  # проверка , вывод Trye
print("\nIs car =='audi'? I predict False.")
print(car == "audi")  # проверка , вывод False

car = "chevrolet"
print("\nIs car == 'chevrolet'? I predict true.")
print(car == "chevrolet")
car = "mazda"
print("\nIs car == 'mazda'? I predict true.")
print(car == "mazda")
car = "mersedes"
print("\nIs car == 'mersedes'? I predict true.")
print(car == "mersedes")
car = "bmw"
print("\nIs car == 'bmw'? I predict true.")
print(car == "bmw")
car = "juke"
print("\nIs car == 'juke'? I predict true.")
print(car == "juke")
car = "chevrolet"
print("\nIs car == 'chevrolet'? I predict False.")
print(car == "audi")
car = "mazda"
print("\nIs car == 'mazda'? I predict False.")
print(car == "nissan")
car = "mersedes"
print("\nIs car == 'mersedes'? I predict False.")
print(car == "bmw")
car = "bmw"
print("\nIs car == 'bmw'? I predict False.")
print(car == "mersedes")
car = "juke"
print("\nIs car == 'juke'? I predict False.")
print(car == "lada")

number = 14
if number == 14:
    print("\nTrue")
else:
    print("\nFasle")
number = 14
if number == 17:
    print("\nTrue")
else:
    print("\nFasle")
name = "Amilia"
if name.upper() == "Amilia":
    print("\nTrue")
else:
    print("\nFasle")
name = "amilia"
if name.title() == "Amilia":
    print("\nTrue")
else:
    print("\nFasle")
name = "AMILIA"
if name.lower() == "amilia":
    print("\nTrue")
else:
    print("\nFasle")
name = "AMILIA"
if name.lower() == "Amilia":
    print("\nTrue")
else:
    print("\nFasle")
number = 12
if number <= 14:
    print("\nTrue")
else:
    print("\nFasle")
number = 15
if number <= 14:
    print("\nTrue")
else:
    print("\nFasle")
number = 154
if number >= 14:
    print("\nTrue")
else:
    print("\nFasle")
number = 154
if number >= 1400:
    print("\nTrue")
else:
    print("\nFasle")
number = 154
if number <= 1400 and number == 154:
    print("\nTrue")
else:
    print("\nFasle")
number = 154
if number >= 1400 and number == 154:
    print("\nTrue")
else:
    print("\nFasle")
number = 154
if number <= 1400 or number == 154:
    print("\nTrue")
else:
    print("\nFasle")
number = 154
if number >= 1400 or number == 155:
    print("\nTrue")
else:
    print("\nFasle")
banned_list = ["Mark", "Roma", "Masha"]
user = "Amilia"
if user not in banned_list:
    print(f"{user.title()}, you can post a response if you wish.")
else:
    print(f"{user.title()}, not can a publish post")

banned_list = ["Mark", "Roma", "Masha"]
user = "Mark"
if user in banned_list:
    print(f"{user.title()}, you do not have the right to bublish a post.")
else:
    print(f"{user.title()}, can a publish post")
