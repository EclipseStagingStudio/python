my_foods = ['cola','cheese','ice cream','pizza','falafel','carrot cake']
print('My very favorit food:', end= ' ')
print(*my_foods[:3], sep= ", " , end= ".\n\n")
print('My not very favorit food:', end= ' ')
print(*my_foods[3:5], sep= ", " , end= ".\n\n")
print('My rarely food:', end= ' ')
print(*my_foods[-3:], sep= ", " , end= ".\n\n")
# 4.11
pizzas = ['pepperoni','margherita','bavarskaia','cheese pizza','pesto']
friend_pizzas = pizzas[:]
friend_pizzas.insert(2, 'marinara')
print(f'My love: {", ".join(pizzas)}')
print(f'My friend love: {", ".join(friend_pizzas)}')
for friend in friend_pizzas:
    print(f'My favoritos: {friend}')
for my in pizzas:
    print(f'My favorite: {my}') 
