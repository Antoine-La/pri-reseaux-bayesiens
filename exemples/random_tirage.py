import random
p = 0.6
freq = 10000
compteur = 0
for i in range(freq):

    value = random.random() < 0.3
    if value == True:
        compteur += 1
    else:
        compteur += 0

print(compteur/freq)