from livre import Livre

livre = Livre("1984", "George Orwell", 1949, 9.90)
print(livre.to_json())

promo = livre.promo(7.50)
print(promo.to_json())
print(livre.prix)