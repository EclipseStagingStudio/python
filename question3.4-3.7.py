friend = ["Anton", "Den", "Sasha", "I"]
Welcome = "Hello welcome to me house"
guest = friend.pop(
    3
)  # выводит при помощи pop пользователя, загончяет его в переменныю, вырезал из списка  имя
print(f"\n{Welcome} {guest}")
print(guest)
not_visit = friend.pop(2)  # вырезал из списка и заключил в переменную
print(f"{not_visit} won't be able to come ,for a visit")
friend.insert(2, " Lisa")  # вставил имя а список
print(friend)
del friend[2]
print(friend)
guest = friend.pop(
    1
)  # так делать не обязательно , потому что тяжело следить за состоянием списка строка 20 делать так !
grom = friend.pop(0)
print(f"{Welcome} {guest}")  # после использования pop из списка исчезает этот элемент
print(f"{Welcome} {grom}")
print("I found a large table")
friend.insert(0, "Nekit")
friend.insert(1, "Liza")
friend.append("Dasha")
print(f"Притвет, {friend[2]} приглошаю тебя на вечеринку!")
print(f"Притвет, {friend[1]} приглошаю тебя на вечеринку!")
print(f"Притвет, {friend[0]} приглошаю тебя на вечеринку!")
print("I'm sorry , the table dosen't have ime to bring me in on time")
dasha = friend.pop(2)
print(f"Прости {dasha}, но ты не сможешь меня посетить.")
print(f"{friend[0]}, для тебя приглошение остается в силе.")
print(f"{friend[1]}, для тебя приглошение остается в силе.")
del friend[0]
del friend[0]
print(friend)
