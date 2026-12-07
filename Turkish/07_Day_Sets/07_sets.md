<div align="center">
  <h1> 30 Günde Python: 7. Gün - Kümeler (Sets)</h1>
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

[<< 6. Gün](../06_Day_Tuples/06_tuples.md) | [8. Gün >>](../08_Day_Dictionaries/08_dictionaries.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 7. Gün](#-7-gün)
  - [Kümeler (Sets)](#kümeler-sets)
    - [Küme Oluşturma](#küme-oluşturma)
    - [Küme Uzunluğunu Alma](#küme-uzunluğunu-alma)
    - [Kümedeki Elemanlara Erişme](#kümedeki-elemanlara-erişme)
    - [Eleman Kontrolü](#eleman-kontrolü)
    - [Kümeye Eleman Ekleme](#kümeye-eleman-ekleme)
    - [Kümeden Eleman Kaldırma](#kümeden-eleman-kaldırma)
    - [Kümedeki Elemanları Temizleme](#kümedeki-elemanları-temizleme)
    - [Kümeyi Silme](#kümeyi-silme)
    - [Listeyi Kümeye Dönüştürme](#listeyi-kümeye-dönüştürme)
    - [Kümeleri Birleştirme](#kümeleri-birleştirme)
    - [Kesişim Elemanlarını Bulma](#kesişim-elemanlarını-bulma)
    - [Alt Küme ve Üst Küme Kontrolü](#alt-küme-ve-üst-küme-kontrolü)
    - [İki Küme Arasındaki Farkı Bulma](#i̇ki-küme-arasındaki-farkı-bulma)
    - [İki Küme Arasındaki Simetrik Farkı Bulma](#i̇ki-küme-arasındaki-simetrik-farkı-bulma)
    - [Ayrık Kümeleri Kontrol Etme](#ayrık-kümeleri-kontrol-etme)
  - [💻 Alıştırmalar: 7. Gün](#-alıştırmalar-7-gün)
    - [Alıştırmalar: Seviye 1](#alıştırmalar-seviye-1)
    - [Alıştırmalar: Seviye 2](#alıştırmalar-seviye-2)
    - [Alıştırmalar: Seviye 3](#alıştırmalar-seviye-3)

# 📘 7. Gün

## Kümeler (Sets)

Küme (`set`), elemanlardan oluşan bir koleksiyondur. Sizi ilkokul veya lise matematik derslerinize geri götüreyim. Matematikteki küme tanımı Python'da da geçerlidir. Küme, sırasız ve indekslenmemiş, birbirinden farklı elemanlardan oluşan bir koleksiyondur. Python'da `set` benzersiz (tekil) elemanları saklamak için kullanılır ve kümeler arasında *birleşim* (`union`), *kesişim* (`intersection`), *fark* (`difference`), *simetrik fark* (`symmetric difference`), *alt küme* (`subset`), *üst küme* (`superset`) ve *ayrık küme* (`disjoint set`) işlemlerini bulmak mümkündür.

### Küme Oluşturma

Boş bir küme oluşturmak için `set()` fonksiyonunu kullanırız. Boş süslü parantezler `{}` ise bir sözlük (`dictionary`) oluşturur.

- Boş küme oluşturma

```py
# söz dizimi
st = set()
```

- Başlangıç elemanlarıyla küme oluşturma

```py
# söz dizimi
st = {'item1', 'item2', 'item3', 'item4'}
```

**Örnek:**

```py
# söz dizimi
fruits = {'banana', 'orange', 'mango', 'lemon'}
```

### Küme Uzunluğunu Alma

Bir kümenin uzunluğunu bulmak için `len()` fonksiyonunu kullanırız.

```py
# söz dizimi
st = {'item1', 'item2', 'item3', 'item4'}
len(st)
```

**Örnek:**

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
len(fruits)
```

### Kümedeki Elemanlara Erişme

Elemanlara erişmek için döngüleri kullanırız. Bunu döngüler bölümünde göreceğiz.

### Eleman Kontrolü

Bir elemanın kümede bulunup bulunmadığını kontrol etmek için `in` üyelik operatörünü kullanırız.

```py
# söz dizimi
st = {'item1', 'item2', 'item3', 'item4'}
print("Does set st contain item3? ", 'item3' in st) # Does set st contain item3? True
```

**Örnek:**

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
print('mango' in fruits ) # True
```

### Kümeye Eleman Ekleme

Bir küme oluşturulduktan sonra mevcut elemanlarını değiştiremeyiz, ancak yeni elemanlar ekleyebiliriz.

- `add()` kullanarak tek bir eleman ekleme

```py
# söz dizimi
st = {'item1', 'item2', 'item3', 'item4'}
st.add('item5')
```

**Örnek:**

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
fruits.add('lime')
```

- `update()` kullanarak birden fazla eleman ekleme:
  `update()` metodu bir kümeye birden fazla eleman eklemeye olanak tanır. `update()` bir liste (veya yinelenebilir bir nesne) argümanı alır.

```py
# söz dizimi
st = {'item1', 'item2', 'item3', 'item4'}
st.update(['item5','item6','item7'])
```

**Örnek:**

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
vegetables = ('tomato', 'potato', 'cabbage','onion', 'carrot')
fruits.update(vegetables)
```

### Kümeden Eleman Kaldırma

`remove()` metodunu kullanarak bir kümeden eleman kaldırabiliriz. Eleman bulunamazsa `remove()` metodu hata fırlatır; bu yüzden elemanın verilen kümede bulunup bulunmadığını kontrol etmek iyi olur. Ancak `discard()` metodu eleman bulunamadığında herhangi bir hata fırlatmaz.

```py
# söz dizimi
st = {'item1', 'item2', 'item3', 'item4'}
st.remove('item2')
```

`pop()` metodu kümeden rastgele bir eleman kaldırır ve kaldırılan elemanı döndürür.

**Örnek:**

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
fruits.pop()  # kümeden rastgele bir eleman kaldırır
```

Kaldırılan elemanı yakalamak istersek:

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
removed_item = fruits.pop() 
```

### Kümedeki Elemanları Temizleme

Kümeyi temizlemek veya boşaltmak istiyorsak `clear()` metodunu kullanırız.

```py
# söz dizimi
st = {'item1', 'item2', 'item3', 'item4'}
st.clear()
```

**Örnek:**

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
fruits.clear()
print(fruits) # set()
```

### Kümeyi Silme

Kümenin kendisini tamamen silmek istiyorsak `del` operatörünü kullanırız.

```py
# söz dizimi
st = {'item1', 'item2', 'item3', 'item4'}
del st
```

**Örnek:**

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
del fruits
```

### Listeyi Kümeye Dönüştürme

Listeyi kümeye, kümeyi de listeye dönüştürebiliriz. Listeyi kümeye dönüştürmek yinelenen elemanları kaldırır ve yalnızca benzersiz elemanlar korunur.

```py
# söz dizimi
lst = ['item1', 'item2', 'item3', 'item4', 'item1']
st = set(lst)  # {'item2', 'item4', 'item1', 'item3'} - sıra rastgeledir, çünkü kümeler genel olarak sırasızdır
```

**Örnek:**

```py
fruits = ['banana', 'orange', 'mango', 'lemon','orange', 'banana']
fruits = set(fruits) # {'mango', 'lemon', 'banana', 'orange'}
```

### Kümeleri Birleştirme

İki kümeyi `union()`, `update()` metotlarını veya `|` sembolünü kullanarak birleştirebiliriz.

- Union (`union()`):
  Bu metot yeni bir küme döndürür.

```py
# söz dizimi
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item5', 'item6', 'item7', 'item8'}
st3 = st1.union(st2) # st3 = st1 | st2
```

**Örnek:**

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
vegetables = {'tomato', 'potato', 'cabbage','onion', 'carrot'}
print(fruits.union(vegetables)) # {'lemon', 'carrot', 'tomato', 'banana', 'mango', 'orange', 'cabbage', 'potato', 'onion'}
# veya şu şekilde kullanılabilir: print(fruits | vegetables)
```

- Update (`update()`):
  Bu metot bir kümenin elemanlarını verilen diğer kümenin içine ekler.

```py
# söz dizimi
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item5', 'item6', 'item7', 'item8'}
st1.update(st2) # st2 içeriği st1'e eklenir
```

**Örnek:**

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
vegetables = {'tomato', 'potato', 'cabbage','onion', 'carrot'}
fruits.update(vegetables)
print(fruits) # {'lemon', 'carrot', 'tomato', 'banana', 'mango', 'orange', 'cabbage', 'potato', 'onion'}
```

### Kesişim Elemanlarını Bulma

Kesişim (`intersection`), her iki kümede de ortak olan elemanların kümesini döndürür veya `&` sembolü ile bulunur. Örneğe bakın:

```py
# söz dizimi
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item3', 'item2'}
st1.intersection(st2) # {'item3', 'item2'}
# veya şu şekilde kullanılabilir: st1 & st2
```

**Örnek:**

```py
whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
even_numbers = {0, 2, 4, 6, 8, 10}
whole_numbers.intersection(even_numbers) # {0, 2, 4, 6, 8, 10}

python = {'p', 'y', 't', 'h', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.intersection(dragon)     # {'o', 'n'}
# python & dragon
```

### Alt Küme ve Üst Küme Kontrolü

Bir küme, başka kümelerin alt kümesi (`subset`) veya üst kümesi (`superset`) olabilir:

- Alt küme: `issubset()`
- Üst küme: `issuperset()`

```py
# söz dizimi
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
st2.issubset(st1) # True
st1.issuperset(st2) # True
```

**Örnek:**

```py
whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
even_numbers = {0, 2, 4, 6, 8, 10}
whole_numbers.issubset(even_numbers) # False, çünkü üst kümedir
whole_numbers.issuperset(even_numbers) # True

python = {'p', 'y', 't', 'h', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.issubset(dragon)     # False
```

### İki Küme Arasındaki Farkı Bulma

İki küme arasındaki farkı döndürür veya `-` sembolü ile bulunur.

```py
# söz dizimi
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
st2.difference(st1) # set() : st2 - st1
st1.difference(st2) # {'item1', 'item4'} => st1\st2 : st1 - st2
```

**Örnek:**

```py
whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
even_numbers = {0, 2, 4, 6, 8, 10}
whole_numbers.difference(even_numbers) # {1, 3, 5, 7, 9}

python = {'p', 'y', 't', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.difference(dragon)     # {'p', 'y', 't'} - sonuç sırasızdır (kümelerin özelliği)
# python - dragon
dragon.difference(python)     # {'d', 'r', 'a', 'g'}
# dragon - python
```

### İki Küme Arasındaki Simetrik Farkı Bulma

İki küme arasındaki simetrik farkı döndürür. Yani her iki kümede de ortak olarak bulunan elemanlar hariç, iki kümedeki tüm elemanları içeren bir küme döndürür; matematiksel olarak: `(A\B) ∪ (B\A)`

```py
# söz dizimi
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
# (A\B)∪(B\A) anlamına gelir
st2.symmetric_difference(st1) # {'item1', 'item4'} : st2 ^ st1
```

**Örnek:**

```py
whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
some_numbers = {1, 2, 3, 4, 5}
whole_numbers.symmetric_difference(some_numbers) # {0, 6, 7, 8, 9, 10}

python = {'p', 'y', 't', 'h', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.symmetric_difference(dragon)  # {'r', 't', 'p', 'y', 'g', 'a', 'd', 'h'}
# python ^ dragon
```

### Ayrık Kümeleri Kontrol Etme

İki kümenin ortak bir elemanı yoksa bunlara ayrık kümeler (`disjoint sets`) denir. İki kümenin ortak elemana sahip olup olmadığını `isdisjoint()` metodunu kullanarak kontrol edebiliriz.

```py
# söz dizimi
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
st2.isdisjoint(st1) # False
```

**Örnek:**

```py
even_numbers = {0, 2, 4 ,6, 8}
odd_numbers = {1, 3, 5, 7, 9}
even_numbers.isdisjoint(odd_numbers) # True, çünkü ortak eleman yok

python = {'p', 'y', 't', 'h', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.isdisjoint(dragon)  # False, ortak elemanlar var {'o', 'n'}
```

🌕 Yükselen bir yıldızsın. 7. gün görevlerini tamamladın ve mükemmelliğe giden yolda 7 adım öne geçtin. Şimdi zihnin ve pratik becerilerin için biraz alıştırma yapma zamanı.

## 💻 Alıştırmalar: 7. Gün

```py
# kümeler
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]
```

### Alıştırmalar: Seviye 1

1. `it_companies` kümesinin uzunluğunu bulun.
2. `it_companies` kümesine `'Twitter'` ekleyin.
3. `it_companies` kümesine aynı anda birden fazla bilişim şirketi ekleyin.
4. `it_companies` kümesinden şirketlerden birini kaldırın.
5. `remove` ve `discard` arasındaki fark nedir?

### Alıştırmalar: Seviye 2

1. `A` ve `B` kümelerini birleştirin.
2. `A` kesişim `B`'yi bulun.
3. `A`, `B`'nin alt kümesi midir?
4. `A` ve `B` ayrık kümeler midir?
5. `A` ile `B`'yi ve `B` ile `A`'yı birleştirin.
6. `A` ve `B` arasındaki simetrik fark nedir?
7. Kümeleri tamamen silin.

### Alıştırmalar: Seviye 3

1. `age` listesini bir kümeye dönüştürün ve listenin uzunluğu ile kümenin uzunluğunu karşılaştırın; hangisi daha büyüktür?
2. Şu veri tipleri arasındaki farkı açıklayın: `string`, `list`, `tuple` ve `set`.
3. *I am a teacher and I love to inspire and teach people.* Cümlede kaç tane benzersiz kelime kullanılmıştır? Benzersiz kelimeleri elde etmek için `split` metodunu ve `set` yapısını kullanın.

🎉 TEBRİKLER! 🎉

[<< 6. Gün](../06_Day_Tuples/06_tuples.md) | [8. Gün >>](../08_Day_Dictionaries/08_dictionaries.md)
