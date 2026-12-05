<div align="center">
  <h1> 30 Günde Python: 5. Gün - Listeler (Lists)</h1>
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

[<< 4. Gün](../04_Day_Strings/04_strings.md) | [6. Gün >>](../06_Day_Tuples/06_tuples.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 5. Gün](#-5-gün)
  - [Listeler (Lists)](#listeler-lists)
    - [Liste Nasıl Oluşturulur?](#liste-nasıl-oluşturulur)
    - [Pozitif İndeksleme ile Liste Elemanlarına Erişme](#pozitif-i̇ndeksleme-ile-liste-elemanlarına-erişme)
    - [Negatif İndeksleme ile Liste Elemanlarına Erişme](#negatif-i̇ndeksleme-ile-liste-elemanlarına-erişme)
    - [Liste Elemanlarını Paketinden Çıkarma (Unpacking)](#liste-elemanlarını-paketinden-çıkarma-unpacking)
    - [Listeden Eleman Dilimleme (Slicing)](#listeden-eleman-dilimleme-slicing)
    - [Listeleri Değiştirme (Modifying Lists)](#listeleri-değiştirme-modifying-lists)
    - [Listede Eleman Kontrolü](#listede-eleman-kontrolü)
    - [Listeye Eleman Ekleme](#listeye-eleman-ekleme)
    - [Listeye Belirli Bir Konuma Eleman Ekleme](#listeye-belirli-bir-konuma-eleman-ekleme)
    - [Listeden Eleman Kaldırma](#listeden-eleman-kaldırma)
    - [Pop Kullanarak Eleman Kaldırma](#pop-kullanarak-eleman-kaldırma)
    - [Del Kullanarak Eleman Kaldırma](#del-kullanarak-eleman-kaldırma)
    - [Liste Elemanlarını Temizleme](#liste-elemanlarını-temizleme)
    - [Liste Kopyalama](#liste-kopyalama)
    - [Listeleri Birleştirme](#listeleri-birleştirme)
    - [Listede Eleman Sayma](#listede-eleman-sayma)
    - [Bir Elemanın Dizinini (Index) Bulma](#bir-elemanın-dizinini-index-bulma)
    - [Listeyi Ters Çevirme](#listeyi-ters-çevirme)
    - [Liste Elemanlarını Sıralama](#liste-elemanlarını-sıralama)
  - [💻 Alıştırmalar: 5. Gün](#-alıştırmalar-5-gün)
    - [Alıştırmalar: Seviye 1](#alıştırmalar-seviye-1)
    - [Alıştırmalar: Seviye 2](#alıştırmalar-seviye-2)

# 📘 5. Gün

## Listeler (Lists)

Python'da dört koleksiyon veri tipi vardır:

- **List (Liste):** Sıralı ve değiştirilebilir (`modifiable`) bir koleksiyondur. Yinelenen (aynı) elemanlara izin verir.
- **Tuple (Demet):** Sıralı ve değiştirilemez (`immutable`) bir koleksiyondur. Yinelenen elemanlara izin verir.
- **Set (Küme):** Sırasız, indekslenemeyen ve elemanları doğrudan değiştirilemeyen bir koleksiyondur, ancak kümeye yeni elemanlar ekleyebiliriz. Yinelenen elemanlara izin verilmez.
- **Dictionary (Sözlük):** Sırasız, değiştirilebilir (`modifiable`) ve indekslenmiş (anahtar-değer yapılı) bir koleksiyondur. Yinelenen anahtarlara izin verilmez.

Liste (`list`), farklı veri tiplerinden oluşabilen, sıralı ve değiştirilebilir (`mutable`) bir koleksiyondur. Bir liste boş olabilir veya farklı veri tiplerinde elemanlar içerebilir.

### Liste Nasıl Oluşturulur?

Python'da iki farklı yolla liste oluşturabiliriz:

- `list()` yerleşik fonksiyonunu kullanarak:

```py
# söz dizimi
lst = list()
```

```py
empty_list = list() # bu boş bir listedir, listede hiç eleman yoktur
print(len(empty_list)) # 0
```

- Köşeli parantez `[]` kullanarak:

```py
# söz dizimi
lst = []
```

```py
empty_list = [] # bu boş bir listedir, listede hiç eleman yoktur
print(len(empty_list)) # 0
```

Başlangıç değerlerine sahip listeler. Bir listenin uzunluğunu bulmak için `len()` fonksiyonunu kullanırız.

```py
fruits = ['banana', 'orange', 'mango', 'lemon']                     # meyve listesi
vegetables = ['Tomato', 'Potato', 'Cabbage','Onion', 'Carrot']      # sebze listesi
animal_products = ['milk', 'meat', 'butter', 'yoghurt']             # hayvansal ürünler listesi
web_techs = ['HTML', 'CSS', 'JS', 'React','Redux', 'Node', 'MongDB'] # web teknolojileri listesi
countries = ['Finland', 'Estonia', 'Denmark', 'Sweden', 'Norway'] 

# Listeleri ve uzunluklarını yazdır
print('Fruits:', fruits)
print('Number of fruits:', len(fruits))
print('Vegetables:', vegetables)
print('Number of vegetables:', len(vegetables))
print('Animal products:',animal_products)
print('Number of animal products:', len(animal_products))
print('Web technologies:', web_techs)
print('Number of web technologies:', len(web_techs))
print('Countries:', countries)
print('Number of countries:', len(countries))
```

```sh
çıktı
Fruits: ['banana', 'orange', 'mango', 'lemon']
Number of fruits: 4
Vegetables: ['Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot']
Number of vegetables: 5
Animal products: ['milk', 'meat', 'butter', 'yoghurt']
Number of animal products: 4
Web technologies: ['HTML', 'CSS', 'JS', 'React', 'Redux', 'Node', 'MongDB']
Number of web technologies: 7
Countries: ['Finland', 'Estonia', 'Denmark', 'Sweden', 'Norway']
Number of countries: 5
```

- Listeler farklı veri tiplerinde elemanlar içerebilir:

```py
 lst = ['Asabeneh', 250, True, {'country':'Finland', 'city':'Helsinki'}] # farklı veri tipleri içeren liste
```

### Pozitif İndeksleme ile Liste Elemanlarına Erişme

Bir listedeki her elemana dizin (`index`) numarasını kullanarak erişiriz. Liste dizini `0`'dan başlar. Aşağıdaki görsel dizinin nereden başladığını açıkça göstermektedir:
![Liste indeksi](../../images/list_index.png)

```py
fruits = ['banana', 'orange', 'mango', 'lemon']
first_fruit = fruits[0] # ilk elemana dizinini kullanarak erişiyoruz
print(first_fruit)      # banana
second_fruit = fruits[1]
print(second_fruit)     # orange
last_fruit = fruits[3]
print(last_fruit) # lemon
# Son dizin
last_index = len(fruits) - 1
last_fruit = fruits[last_index]
```

### Negatif İndeksleme ile Liste Elemanlarına Erişme

Negatif indeksleme sondan başlamak anlamına gelir; `-1` son elemanı, `-2` sondan ikinci elemanı ifade eder.

![Liste negatif indeksleme](../../images/list_negative_indexing.png)

```py
fruits = ['banana', 'orange', 'mango', 'lemon']
first_fruit = fruits[-4]
last_fruit = fruits[-1]
second_last = fruits[-2]
print(first_fruit)      # banana
print(last_fruit)       # lemon
print(second_last)      # mango
```

### Liste Elemanlarını Paketinden Çıkarma (Unpacking)

```py
lst = ['item1','item2','item3', 'item4', 'item5']
first_item, second_item, third_item, *rest = lst
print(first_item)     # item1
print(second_item)    # item2
print(third_item)     # item3
print(rest)           # ['item4', 'item5']
```

```py
# İlk Örnek
fruits = ['banana', 'orange', 'mango', 'lemon','lime','apple']
first_fruit, second_fruit, third_fruit, *rest = fruits 
print(first_fruit)     # banana
print(second_fruit)    # orange
print(third_fruit)     # mango
print(rest)           # ['lemon','lime','apple']
# Liste paketini açma ile ilgili İkinci Örnek
first, second, third,*rest, tenth = [1,2,3,4,5,6,7,8,9,10]
print(first)          # 1
print(second)         # 2
print(third)          # 3
print(rest)           # [4,5,6,7,8,9]
print(tenth)          # 10
# Liste paketini açma ile ilgili Üçüncü Örnek
countries = ['Germany', 'France','Belgium','Sweden','Denmark','Finland','Norway','Iceland','Estonia']
gr, fr, bg, sw, *scandic, es = countries
print(gr) 
print(fr)
print(bg)
print(sw)
print(scandic)
print(es)
```

### Listeden Eleman Dilimleme (Slicing)

- Pozitif İndeksleme: Başlangıç (`start`), bitiş (`end`) ve adım (`step`) değerlerini belirterek pozitif dizin aralığı tanımlayabiliriz; dönüş değeri yeni bir liste olur. (Varsayılan değerler: `start = 0`, `end = len(lst) - 1` (son eleman), `step = 1`)

```py
fruits = ['banana', 'orange', 'mango', 'lemon']
all_fruits = fruits[0:4] # tüm meyveleri döndürür
# bu da yukarıdakiyle aynı sonucu verir
all_fruits = fruits[0:] # nerede duracağını belirtmezsek geri kalan tüm elemanları alır
orange_and_mango = fruits[1:3] # bitiş dizinini dahil etmez
orange_mango_lemon = fruits[1:]
orange_and_lemon = fruits[::2] # burada 3. argüman olan adım (step) değerini kullandık. Her 2. elemanı alır - ['banana', 'mango']
```

- Negatif İndeksleme: Başlangıç, bitiş ve adım değerlerini belirterek negatif dizin aralığı tanımlayabiliriz; dönüş değeri yeni bir liste olur.

```py
fruits = ['banana', 'orange', 'mango', 'lemon']
all_fruits = fruits[-4:] # tüm meyveleri döndürür
orange_and_mango = fruits[-3:-1] # son dizini dahil etmez, ['orange', 'mango']
orange_mango_lemon = fruits[-3:] # -3'ten sona kadar olanları verir, ['orange', 'mango', 'lemon']
reverse_fruits = fruits[::-1] # negatif adım değeri listeyi ters sırada alır, ['lemon', 'mango', 'orange', 'banana']
```

### Listeleri Değiştirme (Modifying Lists)

Liste, değiştirilebilir (`mutable` / `modifiable`) sıralı bir eleman koleksiyonudur. Meyve listesini değiştirelim.

```py
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits[0] = 'avocado'
print(fruits)       #  ['avocado', 'orange', 'mango', 'lemon']
fruits[1] = 'apple'
print(fruits)       #  ['avocado', 'apple', 'mango', 'lemon']
last_index = len(fruits) - 1
fruits[last_index] = 'lime'
print(fruits)        #  ['avocado', 'apple', 'mango', 'lime']
```

### Listede Eleman Kontrolü

Bir elemanın listenin üyesi olup olmadığını `in` operatörünü kullanarak kontrol edebiliriz. Aşağıdaki örneğe bakın.

```py
fruits = ['banana', 'orange', 'mango', 'lemon']
does_exist = 'banana' in fruits
print(does_exist)  # True
does_exist = 'lime' in fruits
print(does_exist)  # False
```

### Listeye Eleman Ekleme

Mevcut bir listenin sonuna eleman eklemek için `append()` metodunu kullanırız.

```py
# söz dizimi
lst = list()
lst.append(item)
```

```py
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.append('apple')
print(fruits)           # ['banana', 'orange', 'mango', 'lemon', 'apple']
fruits.append('lime')   # ['banana', 'orange', 'mango', 'lemon', 'apple', 'lime']
print(fruits)
```

### Listeye Belirli Bir Konuma Eleman Ekleme

Bir listede belirtilen bir dizine tek bir eleman eklemek için `insert()` metodunu kullanabiliriz. Diğer elemanların sağa kaydırıldığına dikkat edin. `insert()` metodu iki argüman alır: dizin (`index`) ve eklenecek eleman (`item`).

```py
# söz dizimi
lst = ['item1', 'item2']
lst.insert(index, item)
```

```py
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.insert(2, 'apple') # orange ve mango arasına apple ekle
print(fruits)           # ['banana', 'orange', 'apple', 'mango', 'lemon']
fruits.insert(3, 'lime')   # ['banana', 'orange', 'apple', 'lime', 'mango', 'lemon']
print(fruits)
```

### Listeden Eleman Kaldırma

`remove()` metodu belirtilen bir elemanı listeden kaldırır.

```py
# söz dizimi
lst = ['item1', 'item2']
lst.remove(item)
```

```py
fruits = ['banana', 'orange', 'mango', 'lemon', 'banana']
fruits.remove('banana')
print(fruits)  # ['orange', 'mango', 'lemon', 'banana'] - bu metot elemanın listede ilk geçtiği yeri kaldırır
fruits.remove('lemon')
print(fruits)  # ['orange', 'mango', 'banana']
```

### Pop Kullanarak Eleman Kaldırma

`pop()` metodu belirtilen dizindeki elemanı (veya dizin belirtilmemişse son elemanı) kaldırır:

```py
# söz dizimi
lst = ['item1', 'item2']
lst.pop()       # son eleman
lst.pop(index)
```

```py
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.pop()
print(fruits)       # ['banana', 'orange', 'mango']

fruits.pop(0)
print(fruits)       # ['orange', 'mango']
```

### Del Kullanarak Eleman Kaldırma

`del` anahtar kelimesi belirtilen dizindeki elemanı siler ve ayrıca belirli bir dizin aralığındaki elemanları silmek için de kullanılabilir. Listeyi tamamen de silebilir.

```py
# söz dizimi
lst = ['item1', 'item2']
del lst[index] # yalnızca tek bir eleman
del lst        # listeyi tamamen silmek için
```

```py
fruits = ['banana', 'orange', 'mango', 'lemon', 'kiwi', 'lime']
del fruits[0]
print(fruits)       # ['orange', 'mango', 'lemon', 'kiwi', 'lime']
del fruits[1]
print(fruits)       # ['orange', 'lemon', 'kiwi', 'lime']
del fruits[1:3]     # verilen dizinler arasındaki elemanları siler, yani 3. dizindeki elemanı silmez!
print(fruits)       # ['orange', 'lime']
del fruits
print(fruits)       # Şu hatayı vermelidir: NameError: name 'fruits' is not defined
```

### Liste Elemanlarını Temizleme

`clear()` metodu listenin içini boşaltır:

```py
# söz dizimi
lst = ['item1', 'item2']
lst.clear()
```

```py
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.clear()
print(fruits)       # []
```

### Liste Kopyalama

Bir listeyi yeni bir değişkene şu şekilde yeniden atayarak kopyalamak mümkündür: `list2 = list1`. Bu durumda `list2`, `list1`'in bir referansı olur; `list2`'de yaptığımız herhangi bir değişiklik orijinal `list1`'i de değiştirir. Ancak çoğu durumda orijinali değiştirmek istemeyiz, bunun yerine ayrı bir kopyaya sahip olmak isteriz. Yukarıdaki sorundan kaçınmanın yollarından biri `copy()` metodunu kullanmaktır.

```py
# söz dizimi
lst = ['item1', 'item2']
lst_copy = lst.copy()
```

```py
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits_copy = fruits.copy()
print(fruits_copy)       # ['banana', 'orange', 'mango', 'lemon']
```

### Listeleri Birleştirme

Python'da iki veya daha fazla listeyi birleştirmenin (`join` / `concatenate`) birkaç yolu vardır.

- Artı Operatörü (`+`)

```py
# söz dizimi
list3 = list1 + list2
```

```py
positive_numbers = [1, 2, 3, 4, 5]
zero = [0]
negative_numbers = [-5,-4,-3,-2,-1]
integers = negative_numbers + zero + positive_numbers
print(integers) # [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]
fruits = ['banana', 'orange', 'mango', 'lemon']
vegetables = ['Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot']
fruits_and_vegetables = fruits + vegetables
print(fruits_and_vegetables ) # ['banana', 'orange', 'mango', 'lemon', 'Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot']
```

- `extend()` metodunu kullanarak birleştirme:
  `extend()` metodu bir listenin içine başka bir listeyi eklemeye olanak tanır. Aşağıdaki örneğe bakın.

```py
# söz dizimi
list1 = ['item1', 'item2']
list2 = ['item3', 'item4', 'item5']
list1.extend(list2) # ['item1', 'item2', 'item3', 'item4', 'item5']
```

```py
num1 = [0, 1, 2, 3]
num2= [4, 5, 6]
num1.extend(num2)
print('Numbers:', num1) # Numbers: [0, 1, 2, 3, 4, 5, 6]
negative_numbers = [-5,-4,-3,-2,-1]
positive_numbers = [1, 2, 3,4,5]
zero = [0]

negative_numbers.extend(zero)
negative_numbers.extend(positive_numbers)
print('Integers:', negative_numbers) # Integers: [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]
fruits = ['banana', 'orange', 'mango', 'lemon']
vegetables = ['Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot']
fruits.extend(vegetables)
print('Fruits and vegetables:', fruits ) # Fruits and vegetables: ['banana', 'orange', 'mango', 'lemon', 'Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot']
```

### Listede Eleman Sayma

`count()` metodu bir elemanın listede kaç kez geçtiğini döndürür:

```py
# söz dizimi
lst = ['item1', 'item2']
lst.count(item)
```

```py
fruits = ['banana', 'orange', 'mango', 'lemon']
print(fruits.count('orange'))   # 1
ages = [22, 19, 24, 25, 26, 24, 25, 24]
print(ages.count(24))           # 3
```

### Bir Elemanın Dizinini (Index) Bulma

`index()` metodu bir elemanın listedeki dizinini döndürür:

```py
# söz dizimi
lst = ['item1', 'item2']
lst.index(item)
```

```py
fruits = ['banana', 'orange', 'mango', 'lemon']
print(fruits.index('orange'))   # 1
ages = [22, 19, 24, 25, 26, 24, 25, 24]
print(ages.index(24))           # 2, ilk geçtiği yer
```

### Listeyi Ters Çevirme

`reverse()` metodu bir listenin sırasını tersine çevirir.

```py
# söz dizimi
lst = ['item1', 'item2']
lst.reverse()
```

```py
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.reverse()
print(fruits) # ['lemon', 'mango', 'orange', 'banana']
ages = [22, 19, 24, 25, 26, 24, 25, 24]
ages.reverse()
print(ages) # [24, 25, 24, 26, 25, 24, 19, 22]
```

### Liste Elemanlarını Sıralama

Listeleri sıralamak için `sort()` metodunu veya `sorted()` yerleşik fonksiyonunu kullanabiliriz. `sort()` metodu liste elemanlarını artan sırada yeniden düzenler ve orijinal listeyi değiştirir. `sort()` metoduna `reverse=True` argümanı verilirse listeyi azalan sırada düzenler.

- `sort()`: Bu metot orijinal listeyi değiştirir.

  ```py
  # söz dizimi
  lst = ['item1', 'item2']
  lst.sort()                # artan sıralama
  lst.sort(reverse=True)    # azalan sıralama
  ```

  **Örnek:**

  ```py
  fruits = ['banana', 'orange', 'mango', 'lemon']
  fruits.sort()
  print(fruits)             # alfabetik sıraya göre sıralandı, ['banana', 'lemon', 'mango', 'orange']
  fruits.sort(reverse=True)
  print(fruits) # ['orange', 'mango', 'lemon', 'banana']
  ages = [22, 19, 24, 25, 26, 24, 25, 24]
  ages.sort()
  print(ages) #  [19, 22, 24, 24, 24, 25, 25, 26]
 
  ages.sort(reverse=True)
  print(ages) #  [26, 25, 25, 24, 24, 24, 22, 19]
  ```

  `sorted()`: Orijinal listeyi değiştirmeden sıralanmış listeyi döndürür.
  **Örnek:**

  ```py
  fruits = ['banana', 'orange', 'mango', 'lemon']
  print(sorted(fruits))   # ['banana', 'lemon', 'mango', 'orange']
  # Ters sıra
  fruits = ['banana', 'orange', 'mango', 'lemon']
  fruits = sorted(fruits,reverse=True)
  print(fruits)     # ['orange', 'mango', 'lemon', 'banana']
  ```

🌕 Çalışkansın ve şimdiden çok şey başardın. 5. gün görevlerini tamamladın ve mükemmelliğe giden yolda 5 adım öne geçtin. Şimdi zihnin ve pratik becerilerin için biraz alıştırma yapma zamanı.

## 💻 Alıştırmalar: 5. Gün

### Alıştırmalar: Seviye 1

1. Boş bir liste tanımlayın.
2. 5'ten fazla eleman içeren bir liste tanımlayın.
3. Listenizin uzunluğunu bulun.
4. Listenin ilk elemanını, ortadaki elemanını ve son elemanını alın.
5. `mixed_data_types` adında bir liste tanımlayın; içine (adınız, yaşınız, boyunuz, medeni durumunuz, adresiniz) bilgilerini koyun.
6. `it_companies` adında bir liste değişkeni tanımlayın ve başlangıç değerleri olarak `Facebook, Google, Microsoft, Apple, IBM, Oracle` ve `Amazon` değerlerini atayın.
7. Listeyi `print()` kullanarak yazdırın.
8. Listedeki şirket sayısını yazdırın.
9. İlk, ortadaki ve son şirketi yazdırın.
10. Şirketlerden birini değiştirdikten sonra listeyi yazdırın.
11. `it_companies` listesine bir bilişim şirketi ekleyin.
12. Şirketler listesinin ortasına bir bilişim şirketi yerleştirin.
13. `it_companies` isimlerinden birini büyük harfe çevirin (`IBM` hariç!).
14. `it_companies` listesini `'#;&nbsp; '` karakter dizisiyle birleştirin.
15. Belirli bir şirketin `it_companies` listesinde bulunup bulunmadığını kontrol edin.
16. Listeyi `sort()` metodunu kullanarak sıralayın.
17. Listeyi `reverse()` metodunu kullanarak azalan (ters) sırada çevirin.
18. Listedeki ilk 3 şirketi dilimleyerek çıkarın.
19. Listedeki son 3 şirketi dilimleyerek çıkarın.
20. Listedeki ortadaki bilişim şirketini veya şirketlerini dilimleyerek çıkarın.
21. Listedeki ilk bilişim şirketini kaldırın.
22. Listedeki ortadaki bilişim şirketini veya şirketlerini kaldırın.
23. Listedeki son bilişim şirketini kaldırın.
24. Listedeki tüm bilişim şirketlerini kaldırın.
25. `it_companies` listesini tamamen yok edin (`del`).
26. Aşağıdaki listeleri birleştirin:

    ```py
    front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
    back_end = ['Node','Express', 'MongoDB']
    ```

27. 26. sorudaki listeleri birleştirdikten sonra, birleştirilmiş listeyi kopyalayıp `full_stack` adlı bir değişkene atayın; ardından `Redux` elemanından sonra `Python` ve `SQL` ekleyin.

### Alıştırmalar: Seviye 2

1. Aşağıda 10 öğrencinin yaşlarından oluşan bir liste verilmiştir:

```sh
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
```

- Listeyi sıralayın ve en küçük (`min`) ile en büyük (`max`) yaşı bulun.
- En küçük yaşı ve en büyük yaşı listeye tekrar ekleyin.
- Medyan yaşı bulun (ortadaki tek eleman veya ortadaki iki elemanın toplamının ikiye bölümü).
- Ortalama yaşı bulun (tüm elemanların toplamının eleman sayısına bölümü).
- Yaş aralığını (`range`) bulun (`max` eksi `min`).
- `(min - ortalama)` ve `(max - ortalama)` değerlerini karşılaştırın, `abs()` metodunu kullanın.

2. [countries list](https://github.com/Asabeneh/30-Days-Of-Python/tree/master/data/countries.py) içindeki ortanca ülkeyi (veya ülkeleri) bulun.
3. Ülkeler listesini eleman sayısı çiftse iki eşit listeye bölün; çift değilse ilk yarıda bir ülke fazla olacak şekilde bölün.
4. `['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']` listesindeki ilk üç ülkeyi değişkenlere açın ve geri kalanını `scandic_countries` olarak ayırın.

🎉 TEBRİKLER! 🎉

[<< 4. Gün](../04_Day_Strings/04_strings.md) | [6. Gün >>](../06_Day_Tuples/06_tuples.md)
