<div align="center">
  <h1> 30 Günde Python: 6. Gün - Demetler (Tuples)</h1>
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

[<< 5. Gün](../05_Day_Lists/05_lists.md) | [7. Gün >>](../07_Day_Sets/07_sets.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 6. Gün](#-6-gün)
  - [Demetler (Tuples)](#demetler-tuples)
    - [Demet Oluşturma](#demet-oluşturma)
    - [Demet Uzunluğu](#demet-uzunluğu)
    - [Demet Elemanlarına Erişme](#demet-elemanlarına-erişme)
    - [Demetleri Dilimleme (Slicing)](#demetleri-dilimleme-slicing)
    - [Demetleri Listeye Dönüştürme](#demetleri-listeye-dönüştürme)
    - [Demette Eleman Kontrolü](#demette-eleman-kontrolü)
    - [Demetleri Birleştirme](#demetleri-birleştirme)
    - [Demetleri Silme](#demetleri-silme)
  - [💻 Alıştırmalar: 6. Gün](#-alıştırmalar-6-gün)
    - [Alıştırmalar: Seviye 1](#alıştırmalar-seviye-1)
    - [Alıştırmalar: Seviye 2](#alıştırmalar-seviye-2)

# 📘 6. Gün

## Demetler (Tuples)

Demet (`tuple`), farklı veri tiplerinden oluşabilen, sıralı ve değiştirilemez (`immutable`) bir koleksiyondur. Demetler normal parantez `()` ile yazılır. Bir demet oluşturulduktan sonra değerlerini değiştiremeyiz. Değiştirilebilir (`mutable`) olmadığı için bir demette `add`, `insert`, `remove` gibi metotları kullanamayız. Listelerden farklı olarak demetlerin çok az metodu vardır. Demetlerle ilgili metotlar ve işlemler:

- `tuple()`: Boş bir demet oluşturmak için
- `count()`: Bir demette belirtilen elemanın kaç kez geçtiğini saymak için
- `index()`: Bir demette belirtilen elemanın dizinini (indeksini) bulmak için
- `+` operatörü: İki veya daha fazla demeti birleştirip yeni bir demet oluşturmak için

### Demet Oluşturma

- Boş demet: Boş bir demet oluşturma

  ```py
  # söz dizimi
  empty_tuple = ()
  # veya tuple yapıcısını (constructor) kullanarak
  empty_tuple = tuple()
  ```

- Başlangıç değerleriyle demet oluşturma

  ```py
  # söz dizimi
  tpl = ('item1', 'item2','item3')
  ```

  ```py
  fruits = ('banana', 'orange', 'mango', 'lemon')
  ```

### Demet Uzunluğu

Bir demetin uzunluğunu almak için `len()` fonksiyonunu kullanırız.

```py
# söz dizimi
tpl = ('item1', 'item2', 'item3')
len(tpl)
```

### Demet Elemanlarına Erişme

- Pozitif İndeksleme:
  Liste veri tipine benzer şekilde demet elemanlarına erişmek için de pozitif veya negatif indeksleme kullanırız.
  ![Demet elemanlarına erişim](../../images/tuples_index.png)

  ```py
  # Söz dizimi
  tpl = ('item1', 'item2', 'item3')
  first_item = tpl[0]
  second_item = tpl[1]
  ```

  ```py
  fruits = ('banana', 'orange', 'mango', 'lemon')
  first_fruit = fruits[0]
  second_fruit = fruits[1]
  last_index =len(fruits) - 1
  last_fruit = fruits[last_index]
  ```

- Negatif İndeksleme:
  Negatif indeksleme sondan başlamak anlamına gelir; `-1` son elemanı, `-2` sondan ikinci elemanı ve liste/demet uzunluğunun negatifi ilk elemanı ifade eder.
  ![Demet negatif indeksleme](../../images/tuple_negative_indexing.png)

  ```py
  # Söz dizimi
  tpl = ('item1', 'item2', 'item3','item4')
  first_item = tpl[-4]
  second_item = tpl[-3]
  ```

  ```py
  fruits = ('banana', 'orange', 'mango', 'lemon')
  first_fruit = fruits[-4]
  second_fruit = fruits[-3]
  last_fruit = fruits[-1]
  ```

### Demetleri Dilimleme (Slicing)

Demette nereden başlayıp nerede biteceğini belirten bir dizin aralığı vererek bir alt demet dilimleyebiliriz; dönüş değeri belirtilen elemanları içeren yeni bir demet olacaktır.

- Pozitif Dizin Aralığı

  ```py
  # Söz dizimi
  tpl = ('item1', 'item2', 'item3','item4')
  all_items = tpl[0:4]         # tüm elemanlar
  all_items = tpl[0:]          # tüm elemanlar
  middle_two_items = tpl[1:3]  # 3. dizindeki elemanı dahil etmez
  ```

  ```py
  fruits = ('banana', 'orange', 'mango', 'lemon')
  all_fruits = fruits[0:4]    # tüm elemanlar
  all_fruits= fruits[0:]      # tüm elemanlar
  orange_mango = fruits[1:3]  # 3. dizindeki elemanı dahil etmez
  orange_to_the_rest = fruits[1:]
  ```

- Negatif Dizin Aralığı

  ```py
  # Söz dizimi
  tpl = ('item1', 'item2', 'item3','item4')
  all_items = tpl[-4:]           # tüm elemanlar
  middle_two_items = tpl[-3:-1]  # 3. dizindeki (-1) elemanı dahil etmez
  ```

  ```py
  fruits = ('banana', 'orange', 'mango', 'lemon')
  all_fruits = fruits[-4:]      # tüm elemanlar
  orange_mango = fruits[-3:-1]  # 3. dizindeki elemanı dahil etmez
  orange_to_the_rest = fruits[-3:]
  ```

### Demetleri Listeye Dönüştürme

Demetleri listelere, listeleri de demetlere dönüştürebiliriz. Demet değiştirilemezdir (`immutable`); bir demeti değiştirmek istiyorsak onu önce bir listeye dönüştürmeliyiz.

```py
# Söz dizimi
tpl = ('item1', 'item2', 'item3','item4')
lst = list(tpl)
```

```py
fruits = ('banana', 'orange', 'mango', 'lemon')
fruits = list(fruits)
fruits[0] = 'apple'
print(fruits)     # ['apple', 'orange', 'mango', 'lemon']
fruits = tuple(fruits)
print(fruits)     # ('apple', 'orange', 'mango', 'lemon')
```

### Demette Eleman Kontrolü

Bir elemanın demette bulunup bulunmadığını `in` operatörünü kullanarak kontrol edebiliriz; sonuç olarak mantıksal (`boolean`) bir değer döndürür.

```py
# Söz dizimi
tpl = ('item1', 'item2', 'item3','item4')
'item2' in tpl # True
```

```py
fruits = ('banana', 'orange', 'mango', 'lemon')
print('orange' in fruits) # True
print('apple' in fruits) # False
fruits[0] = 'apple' # TypeError: 'tuple' object does not support item assignment
```

### Demetleri Birleştirme

İki veya daha fazla demeti `+` operatörünü kullanarak birleştirebiliriz.

```py
# söz dizimi
tpl1 = ('item1', 'item2', 'item3')
tpl2 = ('item4', 'item5','item6')
tpl3 = tpl1 + tpl2
```

```py
fruits = ('banana', 'orange', 'mango', 'lemon')
vegetables = ('Tomato', 'Potato', 'Cabbage','Onion', 'Carrot')
fruits_and_vegetables = fruits + vegetables
```

### Demetleri Silme

Bir demetten tek bir elemanı kaldırmak mümkün değildir, ancak `del` anahtar kelimesini kullanarak demetin kendisini tamamen silmek mümkündür.

```py
# söz dizimi
tpl1 = ('item1', 'item2', 'item3')
del tpl1
```

```py
fruits = ('banana', 'orange', 'mango', 'lemon')
del fruits
```

🌕 Çok cesursun, buraya kadar gelmeyi başardın. 6. gün görevlerini tamamladın ve mükemmelliğe giden yolda 6 adım öne geçtin. Şimdi zihnin ve pratik becerilerin için biraz alıştırma yapma zamanı.

## 💻 Alıştırmalar: 6. Gün

### Alıştırmalar: Seviye 1

1. Boş bir demet oluşturun.
2. Kız kardeşlerinizin ve erkek kardeşlerinizin isimlerini içeren bir demet oluşturun (hayali kardeşler de olabilir).
3. Erkek kardeşler ve kız kardeşler demetlerini birleştirip `siblings` değişkenine atayın.
4. Kaç tane kardeşiniz var?
5. `siblings` demetini düzenleyip annenizin ve babanızın adını ekleyin ve `family_members` değişkenine atayın.

### Alıştırmalar: Seviye 2

1. `family_members` içinden kardeşleri (`siblings`) ve ebeveynleri (`parents`) paketinden çıkarın (`unpack`).
2. `fruits`, `vegetables` ve `animal_products` demetlerini oluşturun. Bu üç demeti birleştirip `food_stuff_tp` adlı bir değişkene atayın.
3. `food_stuff_tp` demetini `food_stuff_lt` adlı bir listeye dönüştürün.
4. `food_stuff_tp` demetinden veya `food_stuff_lt` listesinden ortadaki elemanı veya elemanları dilimleyerek çıkarın.
5. `food_stuff_lt` listesinden ilk üç elemanı ve son üç elemanı dilimleyerek çıkarın.
6. `food_stuff_tp` demetini tamamen silin.
7. Bir elemanın demette bulunup bulunmadığını kontrol edin:

- `'Estonia'` ülkesinin bir İskandinav (Nordik) ülkesi olup olmadığını kontrol edin.
- `'Iceland'` ülkesinin bir İskandinav (Nordik) ülkesi olup olmadığını kontrol edin.

  ```py
  nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
  ```

🎉 TEBRİKLER! 🎉

[<< 5. Gün](../05_Day_Lists/05_lists.md) | [7. Gün >>](../07_Day_Sets/07_sets.md)
