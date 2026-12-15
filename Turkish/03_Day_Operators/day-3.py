# Python'da Aritmetik İşlemler
# Tam Sayılar (Integers)

print('Toplama: ', 1 + 2)
print('Çıkarma: ', 2 - 1)
print('Çarpma: ', 2 * 3)
# Python'da bölme işlemi ondalıklı sayı (float) döndürür
print('Bölme: ', 4 / 2)
print('Bölme: ', 6 / 2)
print('Bölme: ', 7 / 2)
# Ondalıklı kısmı veya kalanı atarak tam sayı bölmesi yapar
print('Kalan olmadan bölme: ', 7 // 2)
print('Mod alma: ', 3 % 2)                           # Kalanı verir
print('Kalan olmadan bölme: ', 7 // 3)
print('Üs alma: ', 3 ** 2)                           # 3 * 3 anlamına gelir

# Ondalıklı sayılar (Floating numbers)
print('Ondalıklı Sayı, PI:', 3.14)
print('Ondalıklı Sayı, yerçekimi:', 9.81)

# Karmaşık sayılar (Complex numbers)
print('Karmaşık sayı: ', 1 + 1j)
print('Karmaşık sayıları çarpma: ', (1 + 1j) * (1 - 1j))

# Değişkenleri en başta tanımlama

a = 3  # a bir değişken adıdır ve 3 tam sayı (integer) veri tipidir
b = 2  # b bir değişken adıdır ve 2 tam sayı (integer) veri tipidir

# Aritmetik işlemler ve sonucu bir değişkene atama
total = a + b
diff = a - b
product = a * b
division = a / b
remainder = a % b
floor_division = a // b
exponential = a ** b

# total yerine sum da kullanabilirdim ama sum yerleşik bir fonksiyondur; yerleşik fonksiyonların üzerine yazmaktan kaçının
print(total)  # print çıktısını bir metinle etiketlemezseniz sonucun nereden geldiğini anlayamazsınız
print('a + b = ', total)
print('a - b = ', diff)
print('a * b = ', product)
print('a / b = ', division)
print('a % b = ', remainder)
print('a // b = ', floor_division)
print('a ** b = ', exponential)

# Değerleri tanımlama ve bir arada düzenleme
num_one = 3
num_two = 4

# Aritmetik işlemler
total = num_one + num_two
diff = num_two - num_one
product = num_one * num_two
div = num_two / num_one
remainder = num_two % num_one

# Değerleri etiketleriyle yazdırma
print('toplam: ', total)
print('fark: ', diff)
print('çarpım: ', product)
print('bölüm: ', div)
print('kalan: ', remainder)


# Dairenin alanını hesaplama
radius = 10                                 # dairenin yarıçapı
# iki * işareti üs veya kuvvet anlamına gelir
area_of_circle = 3.14 * radius ** 2
print('Dairenin alanı:', area_of_circle)

# Dikdörtgenin alanını hesaplama
length = 10
width = 20
area_of_rectangle = length * width
print('Dikdörtgenin alanı:', area_of_rectangle)

# Bir cismin ağırlığını hesaplama
mass = 75
gravity = 9.81
weight = mass * gravity
print(weight, 'N')

print(3 > 2)     # True, çünkü 3, 2'den büyüktür
print(3 >= 2)    # True, çünkü 3, 2'den büyüktür
print(3 < 2)     # False, çünkü 3, 2'den küçük değildir
print(2 < 3)     # True, çünkü 2, 3'ten küçüktür
print(2 <= 3)    # True, çünkü 2, 3'ten küçüktür
print(3 == 2)    # False, çünkü 3, 2'ye eşit değildir
print(3 != 2)    # True, çünkü 3, 2'ye eşit değildir
print(len('mango') == len('avocado'))  # False
print(len('mango') != len('avocado'))  # True
print(len('mango') < len('avocado'))   # True
print(len('milk') != len('meat'))      # False
print(len('milk') == len('meat'))      # True
print(len('tomato') == len('potato'))  # True
print(len('python') > len('dragon'))   # False

# Boolean karşılaştırması
print('True == True: ', True == True)
print('True == False: ', True == False)
print('False == False:', False == False)
print('True and True: ', True and True)
print('True or False:', True or False)

# Başka bir karşılaştırma yöntemi
# True - çünkü veri değerleri aynıdır
print('1 is 1', 1 is 1)
print('1 is not 2', 1 is not 2)              # True - çünkü 1, 2 değildir
print('A in Asabeneh', 'A' in 'Asabeneh')    # True - A harfi metin içinde bulundu
print('B in Asabeneh', 'B' in 'Asabeneh')    # False - büyük B harfi yok
# True - çünkü 'coding for all' içinde 'coding' kelimesi var
print('coding' in 'coding for all')
print('a in an:', 'a' in 'an')               # True
print('4 is 2 ** 2:', 4 is 2 ** 2)           # True

print(3 > 2 and 4 > 3)   # True - çünkü her iki ifade de doğrudur
print(3 > 2 and 4 < 3)   # False - çünkü ikinci ifade yanlıştır
print(3 < 2 and 4 < 3)   # False - çünkü her iki ifade de yanlıştır
print(3 > 2 or 4 > 3)    # True - çünkü her iki ifade de doğrudur
print(3 > 2 or 4 < 3)    # True - çünkü ifadelerden biri doğrudur
print(3 < 2 or 4 < 3)    # False - çünkü her iki ifade de yanlıştır
print(not 3 > 2)         # False - çünkü 3 > 2 doğrudur, not True ise False verir
print(not True)          # False - Olumsuzlama, not operatörü True değerini False yapar
print(not False)         # True
print(not not True)      # True
print(not not False)     # False
