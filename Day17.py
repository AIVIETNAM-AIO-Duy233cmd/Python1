import random
min = int(input("Min: "))
max = int(input("Max: "))
lan_lap = int(input("so ket qua: "))

result =[]
for _ in range (lan_lap):
    result.append(random.randint(min,max))
print("ket qua truoc", result)

random.shuffle(result)
print("ket qua sau", result)

