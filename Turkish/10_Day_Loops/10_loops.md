<div align="center">
  <h1> 30 Günde Python: 10. Gün - Döngüler (Loops)</h1>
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

[<< 9. Gün](../09_Day_Conditionals/09_conditionals.md) | [11. Gün >>](../11_Day_Functions/11_functions.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 10. Gün](#-10-gün)
  - [Döngüler (Loops)](#döngüler-loops)
    - [While Döngüsü](#while-döngüsü)
    - [Break ve Continue - Bölüm 1](#break-ve-continue---bölüm-1)
    - [For Döngüsü](#for-döngüsü)
    - [Break ve Continue - Bölüm 2](#break-ve-continue---bölüm-2)
    - [Range Fonksiyonu](#range-fonksiyonu)
    - [İç İçe For Döngüsü (Nested For Loop)](#i̇ç-i̇çe-for-döngüsü-nested-for-loop)
    - [For Else](#for-else)
    - [Pass](#pass)
  - [💻 Alıştırmalar: 10. Gün](#-alıştırmalar-10-gün)
    - [Alıştırmalar: Seviye 1](#alıştırmalar-seviye-1)
    - [Alıştırmalar: Seviye 2](#alıştırmalar-seviye-2)
    - [Alıştırmalar: Seviye 3](#alıştırmalar-seviye-3)

# 📘 10. Gün

## Döngüler (Loops)

Hayat rutinlerle doludur. Programlamada da pek çok tekrarlayan görev yaparız. Programlama dilleri tekrarlayan görevlerin üstesinden gelmek için döngüleri kullanır. Python programlama dili de aşağıdaki iki döngü türünü sağlar:

1. `while` döngüsü
2. `for` döngüsü

### While Döngüsü

Bir `while` döngüsü oluşturmak için ayrılmış _while_ kelimesini kullanırız. Belirli bir koşul sağlandığı sürece bir ifade bloğunu tekrar tekrar çalıştırmak için kullanılır. Koşul yanlış (`False`) hale geldiğinde, döngüden sonraki kod satırları çalıştırılmaya devam eder.

```py
  # söz dizimi
while condition:
    code goes here
```

**Örnek:**

```py
count = 0
while count < 5:
    print(count)
    count = count + 1
# 0'dan 4'e kadar yazdırır
```

Yukarıdaki `while` döngüsünde `count` değeri 5 olduğunda koşul yanlış hale gelir. Döngü tam bu noktada durur.
Koşul artık doğru olmadığında bir kod bloğu çalıştırmak istiyorsak _else_ kullanabiliriz.

```py
  # söz dizimi
while condition:
    code goes here
else:
    code goes here
```

**Örnek:**

```py
count = 0
while count < 5:
    print(count)
    count = count + 1
else:
    print(count)
```

Yukarıdaki döngü koşulu `count` değeri 5 olduğunda yanlış olur, döngü durur ve yürütme `else` ifadesinden devam eder. Sonuç olarak ekrana 5 yazdırılır.

### Break ve Continue - Bölüm 1

- Break: Döngüden çıkmak veya döngüyü durdurmak istediğimizde `break` kullanırız.

```py
# söz dizimi
while condition:
    code goes here
    if another_condition:
        break
```

**Örnek:**

```py
count = 0
while count < 5:
    print(count)
    count = count + 1
    if count == 3:
        break
```

Yukarıdaki `while` döngüsü yalnızca 0, 1, 2 değerlerini yazdırır; ancak 3'e ulaştığında durur.

- Continue: `continue` ifadesiyle mevcut yinelemeyi (iterasyonu) atlayıp bir sonrakiyle devam edebiliriz:

```py
  # söz dizimi
while condition:
    code goes here
    if another_condition:
        continue
```

**Örnek:**

```py
count = 0
while count < 5:
    if count == 3:
        count += 1
        continue
    print(count)
    count = count + 1
```

Yukarıdaki `while` döngüsü yalnızca 0, 1, 2 ve 4 değerlerini yazdırır (3'ü atlar).

### For Döngüsü

Diğer programlama dillerine benzer şekilde ancak bazı söz dizimi farklılıklarıyla bir `for` döngüsü oluşturmak için _for_ anahtar kelimesi kullanılır. Döngü, bir dizi (yani bir liste, demet, sözlük, küme veya karakter dizisi) üzerinde gezinmek için kullanılır.

- Listede `for` döngüsü kullanımı

```py
# söz dizimi
for iterator in lst:
    code goes here
```

**Örnek:**

```py
numbers = [0, 1, 2, 3, 4, 5]
for number in numbers: # number, listenin elemanlarına başvurmak için kullanılan geçici bir isimdir ve yalnızca bu döngü içinde geçerlidir
    print(number)       # sayılar 0'dan 5'e kadar satır satır yazdırılacaktır
```

- Karakter dizisinde (`string`) `for` döngüsü kullanımı

```py
# söz dizimi
for iterator in string:
    code goes here
```

**Örnek:**

```py
language = 'Python'
for letter in language:
    print(letter)


for i in range(len(language)):
    print(language[i])
```

- Demette (`tuple`) `for` döngüsü kullanımı

```py
# söz dizimi
for iterator in tpl:
    code goes here
```

**Örnek:**

```py
numbers = (0, 1, 2, 3, 4, 5)
for number in numbers:
    print(number)
```

- Sözlükle (`dictionary`) `for` döngüsü kullanımı
  Bir sözlük üzerinde döngü kurmak size sözlüğün anahtarlarını (`key`) verir.

```py
  # söz dizimi
for iterator in dct:
    code goes here
```

**Örnek:**

```py
person = {
    'first_name':'Asabeneh',
    'last_name':'Yetayeh',
    'age':250,
    'country':'Finland',
    'is_marred':True,
    'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address':{
        'street':'Space street',
        'zipcode':'02210'
    }
}
for key in person:
    print(key)

for key, value in person.items():
    print(key, value) # bu şekilde hem anahtarları hem de değerleri yazdırmış oluruz
```

- Kümede (`set`) `for` döngüsü kullanımı

```py
# söz dizimi
for iterator in st:
    code goes here
```

**Örnek:**

```py
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
for company in it_companies:
    print(company)
```

### Break ve Continue - Bölüm 2

Kısa hatırlatma:
_Break_: Döngümüzü tamamlanmadan önce durdurmak istediğimizde `break` kullanırız.

```py
# söz dizimi
for iterator in sequence:
    code goes here
    if condition:
        break
```

**Örnek:**

```py
numbers = (0,1,2,3,4,5)
for number in numbers:
    print(number)
    if number == 3:
        break
```

Yukarıdaki örnekte döngü 3'e ulaştığında durur.

Continue: Döngünün yinelemesindeki bazı adımları atlamak istediğimizde `continue` kullanırız.

```py
  # söz dizimi
for iterator in sequence:
    code goes here
    if condition:
        continue
```

**Örnek:**

```py
numbers = (0,1,2,3,4,5)
for number in numbers:
    print(number)
    if number == 3:
        continue
    print('Next number should be ', number + 1) if number != 5 else print("loop's end") # kısa yazımlı koşullarda hem if hem de else ifadeleri gereklidir
print('outside the loop')
```

Yukarıdaki örnekte sayı 3'e eşitse, koşuldan _sonraki_ (ancak döngünün içindeki) adım atlanır ve kalan yineleme varsa döngünün yürütülmesi devam eder.

### Range Fonksiyonu

_range()_ fonksiyonu bir sayı dizisi döndürmek için kullanılır. _range(start, end, step)_ üç parametre alır: başlangıç, bitiş ve artış miktarı. Varsayılan olarak 0'dan başlar ve artış miktarı 1'dir. `range` dizisi en az 1 argümana (`end`) ihtiyaç duyar.
`range` kullanarak diziler oluşturma:

```py
lst = list(range(11))
print(lst) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
st = set(range(1, 11))    # 2 argüman dizinin başlangıcını ve bitişini belirtir, adım varsayılan olarak 1'dir
print(st) # {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}

lst = list(range(0,11,2))
print(lst) # [0, 2, 4, 6, 8, 10]
st = set(range(0,11,2))
print(st) #  {0, 2, 4, 6, 8, 10}

# başlangıçtan bitişe geriye doğru gitmek için
lst = list(range(11,0,-2))
print(lst) # [11,9,7,5,3,1]
```

```py
# söz dizimi
for iterator in range(start, end, step):
```

**Örnek:**

```py
for number in range(11):
    print(number)   # 11 dahil olmamak üzere 0'dan 10'a kadar yazdırır
```

### İç İçe For Döngüsü (Nested For Loop)

Bir döngünün içine başka döngüler yazabiliriz.

```py
# söz dizimi
for x in y:
    for t in x:
        print(t)
```

**Örnek:**

```py
person = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_marred': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}
for key in person:
    if key == 'skills':
        for skill in person['skills']:
            print(skill)
```

### For Else

Döngü sona erdiğinde bir mesaj veya işlem çalıştırmak istiyorsak `else` kullanırız.

```py
# söz dizimi
for iterator in range(start, end, step):
    do something
else:
    print('The loop ended')
```

**Örnek:**

```py
for number in range(11):
    print(number)   # 11 dahil olmamak üzere 0'dan 10'a kadar yazdırır
else:
    print('The loop stops at', number)
```

### Pass

Python'da iki nokta üst üsteden (`:`) sonra bir ifade gerektiğinde ancak orada herhangi bir kod çalıştırmak istemediğimizde hatalardan kaçınmak için _pass_ kelimesini yazabiliriz. Ayrıca bunu gelecekte yazılacak ifadeler için bir yer tutucu (placeholder) olarak da kullanabiliriz.

**Örnek:**

```py
for number in range(6):
    pass
```

🌕 Büyük bir dönüm noktasına ulaştınız, durdurulamazsınız. Devam edin! 10. gün görevlerini az önce tamamladınız ve mükemmelliğe giden yolda 10 adım öndesiniz. Şimdi beyniniz ve kaslarınız için biraz alıştırma yapın.

## 💻 Alıştırmalar: 10. Gün

### Alıştırmalar: Seviye 1

1. `for` döngüsü kullanarak 0'dan 10'a kadar gezinin, aynı işlemi `while` döngüsü kullanarak da yapın.
2. `for` döngüsü kullanarak 10'dan 0'a kadar gezinin, aynı işlemi `while` döngüsü kullanarak da yapın.
3. `print()` fonksiyonuna yedi çağrı yapan bir döngü yazarak çıktıda aşağıdaki üçgeni elde edin:

   ```py
     #
     ##
     ###
     ####
     #####
     ######
     #######
   ```

4. İç içe döngüler kullanarak aşağıdakini oluşturun:

   ```sh
   # # # # # # # #
   # # # # # # # #
   # # # # # # # #
   # # # # # # # #
   # # # # # # # #
   # # # # # # # #
   # # # # # # # #
   # # # # # # # #
   ```

5. Aşağıdaki deseni yazdırın:

   ```sh
   0 x 0 = 0
   1 x 1 = 1
   2 x 2 = 4
   3 x 3 = 9
   4 x 4 = 16
   5 x 5 = 25
   6 x 6 = 36
   7 x 7 = 49
   8 x 8 = 64
   9 x 9 = 81
   10 x 10 = 100
   ```

6. Bir `for` döngüsü kullanarak `['Python', 'Numpy','Pandas','Django', 'Flask']` listesi üzerinde gezinin ve elemanları yazdırın.
7. 0'dan 100'e kadar gezinmek için `for` döngüsü kullanın ve yalnızca çift sayıları yazdırın.
8. 0'dan 100'e kadar gezinmek için `for` döngüsü kullanın ve yalnızca tek sayıları yazdırın.

### Alıştırmalar: Seviye 2

1. 0'dan 100'e kadar gezinmek için `for` döngüsü kullanın ve tüm sayıların toplamını yazdırın.

```sh
The sum of all numbers is 5050.
```

2. 0'dan 100'e kadar gezinmek için `for` döngüsü kullanın ve tüm çift sayıların toplamını ile tüm tek sayıların toplamını yazdırın.

   ```sh
   The sum of all evens is 2550. And the sum of all odds is 2500.
   ```

### Alıştırmalar: Seviye 3

1. `data` klasörüne gidin ve [countries.py](https://github.com/Asabeneh/30-Days-Of-Python/blob/master/data/countries.py) dosyasını kullanın. Ülkeler üzerinde döngü kurun ve içinde _land_ kelimesi geçen tüm ülkeleri ayıklayın.
2. Bu bir meyve listesidir: `['banana', 'orange', 'mango', 'lemon']`. Döngü kullanarak sıralamayı tersine çevirin.
3. `data` klasörüne gidin ve [countries_data.py](https://github.com/Asabeneh/30-Days-Of-Python/blob/master/data/countries-data.py) dosyasını kullanın.
   1. Verilerdeki toplam dil sayısı kaçtır?
   2. Verilerden en çok konuşulan on dili bulun.
   3. Dünyadaki en kalabalık 10 ülkeyi bulun.

🎉 TEBRİKLER! 🎉

[<< 9. Gün](../09_Day_Conditionals/09_conditionals.md) | [11. Gün >>](../11_Day_Functions/11_functions.md)
