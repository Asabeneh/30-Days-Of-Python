<div align="center">
  <h1> 30 Günde Python: 3. Gün - Operatörler</h1>
  <a class="header-badge" target="_blank" href="https://www.linkedin.com/in/asabeneh/">
  <img src="https://img.shields.io/badge/style--5eba00.svg?label=LinkedIn&logo=linkedin&style=social">
  </a>
  <a class="header-badge" target="_blank" href="https://twitter.com/Asabeneh">
  <img alt="Twitter Follow" src="https://img.shields.io/twitter/follow/asabeneh?style=social">
  </a>

  <sub>Yazar / Author:
  <a href="https://www.linkedin.com/in/asabeneh/" target="_blank">Asabeneh Yetayeh</a><br>
  Türkçe Çeviri: <a href="https://github.com/UmutSimsek22" target="_blank">Umut Şimşek</a> & <a href="https://github.com/sumeyy-max" target="_blank">Sümeyye Kaya</a><br>
  <small> İkinci Baskı: Temmuz 2021</small>
  </sub>
</div>

[<< 2. Gün](../02_Day_Variables_builtin_functions/02_variables_builtin_functions.md) | [4. Gün >>](../04_Day_Strings/04_strings.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 3. Gün](#-3-gün)
  - [Mantıksal Değerler (Boolean)](#mantıksal-değerler-boolean)
  - [Operatörler (Operators)](#operatörler-operators)
    - [Atama Operatörleri (Assignment Operators)](#atama-operatörleri-assignment-operators)
    - [Aritmetik Operatörler (Arithmetic Operators)](#aritmetik-operatörler-arithmetic-operators)
    - [Karşılaştırma Operatörleri (Comparison Operators)](#karşılaştırma-operatörleri-comparison-operators)
    - [Mantıksal Operatörler (Logical Operators)](#mantıksal-operatörler-logical-operators)
  - [💻 Alıştırmalar - 3. Gün](#-alıştırmalar---3-gün)

# 📘 3. Gün

## Mantıksal Değerler (Boolean)

Boolean veri tipi iki değerden birini temsil eder: _True_ (Doğru) veya _False_ (Yanlış). Karşılaştırma operatörlerini kullanmaya başladığımızda bu veri tiplerinin kullanım amacı çok daha net anlaşılacaktır. JavaScript'ten farklı olarak Python'da `True` kelimesinin **T** harfi ve `False` kelimesinin **F** harfi büyük yazılmalıdır.

**Örnek: Boolean Değerler**

```py
print(True)
print(False)
```

## Operatörler (Operators)

Python dili birçok farklı operatör türünü destekler. Bu bölümde bunların en temel olanlarına odaklanacağız.

### Atama Operatörleri (Assignment Operators)

Atama operatörleri değişkenlere değer atamak için kullanılır. Örnek olarak `=` operatörünü ele alalım. Matematikte eşittir işareti iki değerin birbirine eşit olduğunu gösterir; ancak Python'da belirli bir değişkenin içinde bir değer sakladığımız anlamına gelir ve buna atama (assignment) denir. Aşağıdaki tablo [w3schools](https://www.w3schools.com/python/python_operators.asp) kaynağından alınmış Python atama operatörlerini göstermektedir.

![Atama Operatörleri](../../images/assignment_operators.png)

### Aritmetik Operatörler (Arithmetic Operators)

- Toplama (`+`): `a + b`
- Çıkarma (`-`): `a - b`
- Çarpma (`*`): `a * b`
- Bölme (`/`): `a / b`
- Mod Alma (`%`): `a % b`
- Tam Sayı Bölmesi (`//`): `a // b`
- Üs Alma (`**`): `a ** b`

![Aritmetik Operatörler](../../images/arithmetic_operators.png)

**Örnek: Tam Sayılar (Integers)**

```py
# Python'da Aritmetik İşlemler
# Tam Sayılar (Integers)

print('Toplama: ', 1 + 2)               # 3
print('Çıkarma: ', 2 - 1)               # 1
print('Çarpma: ', 2 * 3)                # 6
print('Bölme: ', 4 / 2)                 # 2.0  Python'da bölme işlemi ondalıklı sayı (float) döndürür
print('Bölme: ', 6 / 2)                 # 3.0
print('Bölme: ', 7 / 2)                 # 3.5
print('Kalan olmadan bölme: ', 7 // 2)  # 3, ondalıklı kısmı veya kalanı atar
print('Kalan olmadan bölme: ', 7 // 3)  # 2
print('Mod alma: ', 3 % 2)              # 1, kalanı verir
print('Üs alma: ', 2 ** 3)              # 8 (2 * 2 * 2 anlamına gelir)
```

**Örnek: Ondalıklı Sayılar (Floats)**

```py
# Ondalıklı sayılar
print('Ondalıklı Sayı, PI:', 3.14)
print('Ondalıklı Sayı, yerçekimi:', 9.81)
```

**Örnek: Karmaşık Sayılar (Complex numbers)**

```py
# Karmaşık sayılar
print('Karmaşık sayı: ', 1 + 1j)
print('Karmaşık sayıları çarpma: ', (1 + 1j) * (1 - 1j))
```

Şimdi bir değişken tanımlayıp sayısal bir veri tipi atayalım. Burada tek karakterli değişken isimleri kullanacağım ancak bu tür değişken isimlerini alışkanlık haline getirmemeye dikkat edin. Değişken isimleri her zaman anımsatıcı (anlamlı) olmalıdır.

**Örnek:**

```python
# Değişkenleri en başta tanımlama

a = 3 # a bir değişken adıdır ve 3 tam sayı (integer) veri tipidir
b = 2 # b bir değişken adıdır ve 2 tam sayı (integer) veri tipidir

# Aritmetik işlemler ve sonucu bir değişkene atama
total = a + b
diff = a - b
product = a * b
division = a / b
remainder = a % b
floor_division = a // b
exponential = a ** b

# total yerine sum da kullanabilirdim ama sum yerleşik bir fonksiyondur; yerleşik fonksiyonların üzerine yazmaktan kaçının
print(total) # print çıktısını bir metinle etiketlemezseniz sonucun nereden geldiğini anlayamazsınız
print('a + b = ', total)
print('a - b = ', diff)
print('a * b = ', product)
print('a / b = ', division)
print('a % b = ', remainder)
print('a // b = ', floor_division)
print('a ** b = ', exponential)
```

**Örnek:**

```py
print('== Toplama, Çıkarma, Çarpma, Bölme, Mod Alma ==')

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
```

Şimdi bildiklerimizi birleştirip (alan, hacim, yoğunluk, ağırlık, çevre, mesafe, kuvvet gibi) hesaplamalar yapmaya başlayalım.

**Örnek:**

```py
# Dairenin alanını hesaplama
radius = 10                                 # dairenin yarıçapı
area_of_circle = 3.14 * radius ** 2         # iki * işareti üs veya kuvvet anlamına gelir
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
print(weight, 'N')                          # Ağırlığa birim ekleme

# Bir sıvının yoğunluğunu hesaplama
mass = 75                                   # Kg cinsinden
volume = 0.075                              # metreküp cinsinden
density = mass / volume                     # 1000 Kg/m^3
print(density, 'Kg/m^3')                    # Yoğunluğa birim ekleme
```

### Karşılaştırma Operatörleri (Comparison Operators)

Programlamada değerleri karşılaştırmak için karşılaştırma operatörlerini kullanırız. Bir değerin diğerinden büyük, küçük veya ona eşit olup olmadığını kontrol ederiz. Aşağıdaki tablo [w3schools](https://www.w3schools.com/python/python_operators.asp) kaynağından alınmış Python karşılaştırma operatörlerini göstermektedir.

![Karşılaştırma Operatörleri](../../images/comparison_operators.png)

**Örnek: Karşılaştırma Operatörleri**

```py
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


# İki değeri karşılaştırmak True veya False döndürür

print('True == True: ', True == True)
print('True == False: ', True == False)
print('False == False:', False == False)
```

Yukarıdaki karşılaştırma operatörlerine ek olarak Python şunları da kullanır:

- _is_: Her iki değişken de aynı nesneyse `True` döndürür (`x is y`)
- _is not_: Her iki değişken aynı nesne değilse `True` döndürür (`x is not y`)
- _in_: Sorgulanan liste/metin belirli bir öğeyi içeriyorsa `True` döndürür (`x in y`)
- _not in_: Sorgulanan liste/metin belirli bir öğeyi içermiyorsa `True` döndürür (`x not in y`)

```py
print('1 is 1', 1 is 1)                       # True - çünkü veri değerleri aynıdır
print('1 is not 2', 1 is not 2)               # True - çünkü 1, 2 değildir
print('A in Asabeneh', 'A' in 'Asabeneh')     # True - A harfi metin içinde bulundu
print('B not in Asabeneh', 'B' in 'Asabeneh') # False - büyük B harfi yok
print('coding' in 'coding for all')           # True - çünkü 'coding for all' içinde 'coding' kelimesi var
print('a in an:', 'a' in 'an')                # True
print('4 is 2 ** 2:', 4 is 2 ** 2)            # True
```

### Mantıksal Operatörler (Logical Operators)

Diğer programlama dillerinden farklı olarak Python mantıksal operatörler için _and_ (ve), _or_ (veya) ve _not_ (değil) anahtar kelimelerini kullanır. Mantıksal operatörler koşullu ifadeleri birleştirmek için kullanılır:

![Mantıksal Operatörler](../../images/logical_operators.png)

```py
print(3 > 2 and 4 > 3) # True - çünkü her iki ifade de doğrudur
print(3 > 2 and 4 < 3) # False - çünkü ikinci ifade yanlıştır
print(3 < 2 and 4 < 3) # False - çünkü her iki ifade de yanlıştır
print('True and True: ', True and True)
print(3 > 2 or 4 > 3)  # True - çünkü her iki ifade de doğrudur
print(3 > 2 or 4 < 3)  # True - çünkü ifadelerden biri doğrudur
print(3 < 2 or 4 < 3)  # False - çünkü her iki ifade de yanlıştır
print('True or False:', True or False)
print(not 3 > 2)       # False - çünkü 3 > 2 doğrudur, not True ise False verir
print(not True)        # False - Olumsuzlama, not operatörü True değerini False yapar
print(not False)       # True
print(not not True)    # True
print(not not False)   # False
```

🌕 Enerjiniz sınır tanımıyor! 3. gün konularını da tamamladınız ve hedeflerinize üç adım daha yaklaştınız. Şimdi zihninizi ve becerilerinizi geliştirmek için biraz alıştırma yapma zamanı.

## 💻 Alıştırmalar - 3. Gün

1. Yaşınızı tam sayı (`integer`) değişkeni olarak tanımlayın.
2. Boyunuzu ondalıklı sayı (`float`) değişkeni olarak tanımlayın.
3. Karmaşık sayı (`complex`) tutan bir değişken tanımlayın.
4. Kullanıcıdan bir üçgenin taban ve yüksekliğini girmesini isteyen ve bu üçgenin alanını hesaplayan bir betik yazın (`alan = 0.5 x taban x yükseklik`).

```py
    Tabanı girin: 20
    Yüksekliği girin: 10
    Üçgenin alanı 100
```

5. Kullanıcıdan bir üçgenin `a`, `b` ve `c` kenarlarını girmesini isteyen bir betik yazın. Üçgenin çevresini hesaplayın (`çevre = a + b + c`).

```py
a kenarını girin: 5
b kenarını girin: 4
c kenarını girin: 3
Üçgenin çevresi 12
```

6. Kullanıcıdan girdi (`input`) alarak bir dikdörtgenin uzunluk ve genişliğini alın. Alanını (`alan = uzunluk x genişlik`) ve çevresini (`çevre = 2 x (uzunluk + genişlik)`) hesaplayın.
7. Kullanıcıdan girdi alarak bir dairenin yarıçapını alın. `pi = 3.14` kabul ederek dairenin alanını (`alan = pi x r x r`) ve çevresini (`c = 2 x pi x r`) hesaplayın.
8. `y = 2x - 2` doğrusunun eğimini, x-kesişim noktasını ve y-kesişim noktasını hesaplayın.
9. Eğim formülü `m = (y2 - y1) / (x2 - x1)` şeklindedir. `(2, 2)` noktası ile `(6, 10)` noktası arasındaki eğimi ve [Öklid mesafesini (Euclidean distance)](https://en.wikipedia.org/wiki/Euclidean_distance#:~:text=In%20mathematics%2C%20the%20Euclidean%20distance,being%20called%20the%20Pythagorean%20distance.) bulun.
10. 8. ve 9. görevlerdeki eğimleri karşılaştırın.
11. `y = x^2 + 6x + 9` değerini hesaplayın. Farklı `x` değerleri deneyerek `y` değerinin hangi `x` değerinde `0` olacağını bulun.
12. `'python'` ve `'dragon'` kelimelerinin uzunluklarını bulun ve sonucu `False` çıkan bir karşılaştırma ifadesi yazın.
13. Hem `'python'` hem de `'dragon'` içinde `'on'` ifadesinin bulunup bulunmadığını kontrol etmek için _and_ operatörünü kullanın.
14. _I hope this course is not full of jargon_ cümlesinde _jargon_ kelimesinin geçip geçmediğini kontrol etmek için _in_ operatörünü kullanın.
15. Hem `'dragon'` hem de `'python'` içinde `'on'` ifadesinin bulunmadığını doğrulayan bir ifade yazın.
16. `'python'` metninin uzunluğunu bulun; bu değeri `float` tipine, ardından `string` tipine dönüştürün.
17. Çift sayılar 2'ye kalansız bölünür (kalan sıfırdır). Python kullanarak bir sayının çift olup olmadığını nasıl kontrol edersiniz?
18. `7` sayısının `3` sayısına tam sayı bölmesinin (`7 // 3`), `2.7` sayısının `int` tipine dönüştürülmüş değerine eşit olup olmadığını kontrol edin.
19. `'10'` değerinin tipi ile `10` değerinin tipinin eşit olup olmadığını kontrol edin.
20. `int('9.8')` ifadesinin `10` değerine eşit olup olmadığını kontrol edin.
21. Kullanıcıdan çalışma saatini ve saatlik ücreti girmesini isteyen bir betik yazın. Kişinin haftalık kazancını hesaplayın:

```py
Saatleri girin: 40
Saatlik ücreti girin: 28
Haftalık kazancınız 1120
```

22. Kullanıcıdan yıl sayısını girmesini isteyen bir betik yazın. Bir kişinin kaç saniye yaşayabileceğini hesaplayın (bir kişinin 100 yıl yaşayabildiğini varsayın):

```py
Yaşadığınız yıl sayısını girin: 100
3153600000 saniyedir yaşıyorsunuz.
```

23. Aşağıdaki tabloyu ekrana yazdıran bir Python betiği yazın:

```py
1 1 1 1 1
2 1 2 4 8
3 1 3 9 27
4 1 4 16 64
5 1 5 25 125
```

🎉 TEBRİKLER! 🎉

[<< 2. Gün](../02_Day_Variables_builtin_functions/02_variables_builtin_functions.md) | [4. Gün >>](../04_Day_Strings/04_strings.md)
