list_guests = ["admin", "anton", "amilia", "nekita", "lisa", "ksusha"]
for guest in list_guests:
    if guest == "admin":
        print(f"Hello {guest}, would you like to see the status reports?")
    else:
        print(f"hello {guest}!")

# 5.9
guest_list = ["anton"]
if guest_list:  # проверка на True or False
    for guests in guest_list:
        print(f"\nHello {guests}")
else:
    print("\nWe need to add the guests to the list")

guest_list = []
if guest_list:  # проверка на True or False
    for guests in guest_list:
        print(f"\nHello {guests}")
else:
    print("\nWe need to add the guests to the list")

# 5.10
current_users = ["admin", "anton", "amilia", "nekita", "lisa", "ksusha"]
new_users = ["amilia", "nekita", "lisa", "artem", "lesha", "nika"]
currrent_users_lower = [user.lower() for user in current_users]
for new_user in new_users:
    if new_user.lower() in currrent_users_lower:  # наличие в current_users
        print(f"The name {new_user} already exists choose another one!")
    else:
        print("Yes, you can register")

current_users = ["Admin", "Anton", "amilia", "nekita", "lisa", "ksusha"]
new_users = ["AMILIA", "nekita", "Lisa", "artem", "lesha", "nika"]

# 1. Создаём пустой список и заполняем его через обычный цикл
current_users_lower = []
for user in current_users:
    current_users_lower.append(user.lower())

# 2. А теперь проверяем новых пользователей
for new_user in new_users:
    if new_user.lower() in current_users_lower:
        print(f"The name {new_user} already exists, choose another one!")
    else:
        print("Yes, you can register")
