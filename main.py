#1
sonlar = [-2, -1, 0, 2, 4, 5, 7]

natija = list(filter(lambda el: el > 0 and el % 2 == 0, sonlar))
print(natija)


#2
manfiy_son = [-2, -1, 0, 2, 4, 5, 7]

natija = list(filter(lambda el: el < 0 and el % 2 != 0, manfiy_son))
print(natija)


#3
oraliq = [-5, 1, 5, 10, 15, 20]
print(oraliq)

oraliq2 = list(filter(lambda el: 0 < el < 11, oraliq))
print(oraliq2)


#4
kvadrat = [2, 5, 8, 10]
print(kvadrat)

kvadrat2 = list(filter(lambda el: el ** 2 < 50, kvadrat))
print(kvadrat2)


#5
tugash = [15, 23, 35, 42, 55]
print(tugash)

tugash2 = list(filter(lambda el: el % 10 == 5, tugash))
print(tugash2)


#6
str = ["apple", "banana", "kiwi", "strawberry"]
print(str)

str2 = list(filter(lambda el: len(el) > 5, str))
print(str2)


#7
harf = ["apple", "pear", "grape", "plum"]

natija = list(filter(lambda el: 'a' in el, harf))
print(natija)


#8
katta_harf = ["Ali", "vali", "Sardor", "john"]

natija = list(filter(lambda el: el[0].isupper(), katta_harf))
print(natija)


#9
sonlar = ["123", "abc", "456", "78a"]

natija = list(filter(lambda el: el.isdigit(), sonlar))
print(natija)


#10
bosh = ["", "hello", "", "world"]
print(bosh)

natija = list(filter(lambda el: el != '', bosh))
print(natija)
