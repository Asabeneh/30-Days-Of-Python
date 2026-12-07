<div align="center">
  <h1> 30 Günde Python: 13. Gün - Liste Üreteçleri (List Comprehension)</h1>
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

[<< 12. Gün](../12_Day_Modules/12_modules.md) | [14. Gün >>](../14_Day_Higher_order_functions/14_higher_order_functions.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 13. Gün](#-13-gün)
  - [Liste Üreteçleri (List Comprehension)](#liste-üreteçleri-list-comprehension)
  - [Lambda Fonksiyonu](#lambda-fonksiyonu)
    - [Lambda Fonksiyonu Oluşturma](#lambda-fonksiyonu-oluşturma)
    - [Başka Bir Fonksiyon İçinde Lambda Fonksiyonu](#başka-bir-fonksiyon-i̇çinde-lambda-fonksiyonu)
  - [💻 Alıştırmalar: 13. Gün](#-alıştırmalar-13-gün)

# 📘 13. Gün

## Liste Üreteçleri (List Comprehension)

Python'da liste üreteci (list comprehension), bir diziden liste oluşturmanın özlü bir yoludur. Yeni bir liste oluşturmanın kısa bir yöntemidir. Liste üreteci, _for_ döngüsü kullanarak bir listeyi işlemekten önemli ölçüde daha hızlıdır.

```py
# söz dizimi
[expression for i in iterable if condition]
```

**Örnek: 1**

Örneğin bir karakter dizisini (`string`) karakterlerden oluşan bir listeye dönüştürmek istiyorsanız birkaç yöntem kullanabilirsiniz. Bazılarını görelim:

```py
# Birinci yol
language = 'Python'
lst = list(language) # karakter dizisini listeye dönüştürme
print(type(lst))     # list
print(lst)           # ['P', 'y', 't', 'h', 'o', 'n']

# İkinci yol: liste üreteci (list comprehension)
lst = [i for i in language]
print(type(lst)) # list
print(lst)       # ['P', 'y', 't', 'h', 'o', 'n']

```

**Örnek: 2**

Örneğin sayılardan oluşan bir liste üretmek istiyorsanız:

```py
# Sayılar üretme
numbers = [i for i in range(11)]  # 0'dan 10'a kadar sayılar üretmek için
print(numbers)                    # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Yineleme sırasında matematiksel işlemler yapmak mümkündür
squares = [i * i for i in range(11)]
print(squares)                    # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# Demetlerden (tuples) oluşan bir liste yapmak da mümkündür
numbers = [(i, i * i) for i in range(11)]
print(numbers)                             # [(0, 0), (1, 1), (2, 4), (3, 9), (4, 16), (5, 25)]

```

**Örnek: 3**

Liste üreteci `if` ifadesiyle birleştirilebilir:

```py
# Çift sayılar üretme
even_numbers = [i for i in range(21) if i % 2 == 0]  # 0 ile 21 aralığında çift sayılar listesi üretmek için
print(even_numbers)                    # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20]

# Tek sayılar üretme
odd_numbers = [i for i in range(21) if i % 2 != 0]  # 0 ile 21 aralığında tek sayılar üretmek için
print(odd_numbers)                      # [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
# Sayıları filtreleme: aşağıdaki listeden pozitif çift sayıları filtreleyelim
numbers = [-8, -7, -3, -1, 0, 1, 3, 4, 5, 7, 6, 8, 10]
positive_even_numbers = [i for i in numbers if i % 2 == 0 and i > 0]
print(positive_even_numbers)                    # [4, 6, 8, 10]

# İki boyutlu bir diziyi düzleştirme (flattening)
list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened_list = [ number for row in list_of_lists for number in row]
print(flattened_list)    # [1, 2, 3, 4, 5, 6, 7, 8, 9]
```

## Lambda Fonksiyonu

Lambda fonksiyonu, adı olmayan küçük bir anonim fonksiyondur. İstenilen sayıda argüman alabilir ancak yalnızca tek bir ifadeye sahip olabilir. Lambda fonksiyonu, JavaScript'teki anonim fonksiyonlara benzer. Başka bir fonksiyonun içine anonim bir fonksiyon yazmak istediğimizde buna ihtiyaç duyarız.

### Lambda Fonksiyonu Oluşturma

Bir lambda fonksiyonu oluşturmak için _lambda_ anahtar kelimesini, ardından parametre(ler)i ve ardından bir ifadeyi kullanırız. Aşağıdaki söz dizimine ve örneğe bakın. Lambda fonksiyonu `return` kullanmaz ancak ifadeyi açıkça döndürür.

```py
# söz dizimi
x = lambda param1, param2, param3: param1 + param2 + param3
print(x(arg1, arg2, arg3))
```

**Örnek:**

```py
# İsimli fonksiyon
def add_two_nums(a, b):
    return a + b

print(add_two_nums(2, 3))     # 5
# Yukarıdaki fonksiyonu bir lambda fonksiyonuna dönüştürelim
add_two_nums = lambda a, b: a + b
print(add_two_nums(2,3))    # 5

# Kendi kendini çağıran (self-invoking) lambda fonksiyonu
(lambda a, b: a + b)(2,3) # 5 - sonucu konsolda görmek için print() içine almak gerekir

square = lambda x : x ** 2
print(square(3))    # 9
cube = lambda x : x ** 3
print(cube(3))    # 27

# Birden fazla değişken
multiple_variable = lambda a, b, c: a ** 2 - 3 * b + 4 * c
print(multiple_variable(5, 5, 3)) # 22
```

### Başka Bir Fonksiyon İçinde Lambda Fonksiyonu

Bir lambda fonksiyonunu başka bir fonksiyonun içinde kullanma:

```py
def power(x):
    return lambda n : x ** n

cube = power(2)(3)   # power fonksiyonunun çalışmak için artık ayrı parantezler içinde 2 argümana ihtiyacı vardır
print(cube)          # 8
two_power_of_five = power(2)(5) 
print(two_power_of_five)  # 32
```

🌕 Harika iş çıkarmaya devam edin. İvmeyi koruyun, sınır gökyüzü! 13. gün görevlerini az önce tamamladınız ve mükemmelliğe giden yolda 13 adım öndesiniz. Şimdi beyniniz ve kaslarınız için biraz alıştırma yapın.

## 💻 Alıştırmalar: 13. Gün

1. Liste üreteci kullanarak listedeki yalnızca negatif sayıları ve sıfırı filtreleyin:
   ```py
   numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
   ```
2. Aşağıdaki listelerin listesini tek boyutlu bir listeye düzleştirin:

   ```py
   list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]

   output
   [1, 2, 3, 4, 5, 6, 7, 8, 9]
   ```

3. Liste üreteci kullanarak aşağıdaki demetler (tuples) listesini oluşturun:
   ```py
   [(0, 1, 0, 0, 0, 0, 0),
   (1, 1, 1, 1, 1, 1, 1),
   (2, 1, 2, 4, 8, 16, 32),
   (3, 1, 3, 9, 27, 81, 243),
   (4, 1, 4, 16, 64, 256, 1024),
   (5, 1, 5, 25, 125, 625, 3125),
   (6, 1, 6, 36, 216, 1296, 7776),
   (7, 1, 7, 49, 343, 2401, 16807),
   (8, 1, 8, 64, 512, 4096, 32768),
   (9, 1, 9, 81, 729, 6561, 59049),
   (10, 1, 10, 100, 1000, 10000, 100000)]
   ```
4. Aşağıdaki listeyi yeni bir listeye düzleştirin:
   ```py
   countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
   output:
   [['FINLAND','FIN', 'HELSINKI'], ['SWEDEN', 'SWE', 'STOCKHOLM'], ['NORWAY', 'NOR', 'OSLO']]
   ```
5. Aşağıdaki listeyi sözlüklerden oluşan bir listeye dönüştürün:
   ```py
   countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
   output:
   [{'country': 'FINLAND', 'city': 'HELSINKI'},
   {'country': 'SWEDEN', 'city': 'STOCKHOLM'},
   {'country': 'NORWAY', 'city': 'OSLO'}]
   ```
6. Aşağıdaki listelerin listesini birleştirilmiş karakter dizilerinden oluşan bir listeye dönüştürün:
   ```py
   names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
   output
   ['Asabeneh Yetaeyeh', 'David Smith', 'Donald Trump', 'Bill Gates']
   ```
7. Doğrusal fonksiyonların eğimini (slope) veya y-kesişim noktasını (y-intercept) çözebilen bir lambda fonksiyonu yazın.

🎉 TEBRİKLER! 🎉

[<< 12. Gün](../12_Day_Modules/12_modules.md) | [14. Gün >>](../14_Day_Higher_order_functions/14_higher_order_functions.md)
