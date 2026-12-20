from film import Film

f1 = Film("Inception", "Christopher Nolan", 2010, 8.8)
f2 = Film("Les Temps Modernes", "Charlie Chaplin", 1936, 9.2)

print(f1.to_json())
print(f1.est_classique())
print(f2.est_classique())

recharge = Film.from_json(f1.to_json())
print(recharge == f1)