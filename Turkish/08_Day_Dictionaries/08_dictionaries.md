<div align="center">
  <h1> 30 Günde Python: 8. Gün - Sözlükler (Dictionaries)</h1>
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

[<< 7. Gün](../07_Day_Sets/07_sets.md) | [9. Gün >>](../09_Day_Conditionals/09_conditionals.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 8. Gün](#-8-gün)
  - [Sözlükler (Dictionaries)](#sözlükler-dictionaries)
    - [Sözlük Oluşturma](#sözlük-oluşturma)
    - [Sözlük Uzunluğu](#sözlük-uzunluğu)
    - [Sözlük Elemanlarına Erişme](#sözlük-elemanlarına-erişme)
    - [Sözlüğe Eleman Ekleme](#sözlüğe-eleman-ekleme)
    - [Sözlükteki Elemanları Değiştirme](#sözlükteki-elemanları-değiştirme)
    - [Sözlükte Anahtar Kontrolü](#sözlükte-anahtar-kontrolü)
    - [Sözlükten Anahtar ve Değer Çiftlerini Kaldırma](#sözlükten-anahtar-ve-değer-çiftlerini-kaldırma)
    - [Sözlüğü Eleman Listesine Dönüştürme](#sözlüğü-eleman-listesine-dönüştürme)
    - [Sözlüğü Temizleme](#sözlüğü-temizleme)
    - [Sözlüğü Silme](#sözlüğü-silme)
    - [Sözlük Kopyalama](#sözlük-kopyalama)
    - [Sözlük Anahtarlarını Liste Olarak Alma](#sözlük-anahtarlarını-liste-olarak-alma)
    - [Sözlük Değerlerini Liste Olarak Alma](#sözlük-değerlerini-liste-olarak-alma)
  - [💻 Alıştırmalar: 8. Gün](#-alıştırmalar-8-gün)

# 📘 8. Gün

## Sözlükler (Dictionaries)

Sözlük (`dictionary`), sırasız, değiştirilebilir (`mutable`) ve eşleştirilmiş (`key: value` / anahtar: değer) yapılardan oluşan bir veri tipi koleksiyonudur.

### Sözlük Oluşturma

Bir sözlük oluşturmak için süslü parantez `{}` veya `dict()` yerleşik fonksiyonunu kullanırız.

```py
# söz dizimi
empty_dict = {}
# Değerlere sahip sözlük
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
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
```

Yukarıdaki sözlük, bir değerin herhangi bir veri tipinde (`string`, `boolean`, `list`, `tuple`, `set` veya başka bir `dictionary`) olabileceğini göstermektedir.

### Sözlük Uzunluğu

Sözlükteki `'key: value'` (anahtar: değer) çiftlerinin sayısını kontrol eder.

```py
# söz dizimi
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
print(len(dct)) # 4
```

**Örnek:**

```py
person = {
    'first_name':'Asabeneh',
    'last_name':'Yetayeh',
    'age':250,
    'country':'Finland',
    'is_married':True,
    'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address':{
        'street':'Space street',
        'zipcode':'02210'
    }
    }
print(len(person)) # 7
```

### Sözlük Elemanlarına Erişme

Sözlük elemanlarına anahtar (`key`) adına başvurarak erişebiliriz.

```py
# söz dizimi
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
print(dct['key1']) # value1
print(dct['key4']) # value4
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
print(person['first_name']) # Asabeneh
print(person['country'])    # Finland
print(person['skills'])     # ['JavaScript', 'React', 'Node', 'MongoDB', 'Python']
print(person['skills'][0])  # JavaScript
print(person['address']['street']) # Space street
print(person['city'])       # Hata (KeyError)
```

Anahtar adıyla bir elemana erişirken anahtar sözlükte yoksa hata fırlatılır. Bu hatadan kaçınmak için önce anahtarın var olup olmadığını kontrol etmeli veya `get()` metodunu kullanmalıyız. `get()` metodu, anahtar mevcut değilse `NoneType` nesne veri tipi olan `None` değerini döndürür.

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
print(person.get('first_name')) # Asabeneh
print(person.get('country'))    # Finland
print(person.get('skills')) # ['JavaScript', 'React', 'Node', 'MongoDB', 'Python']
print(person.get('city'))   # None
```

### Sözlüğe Eleman Ekleme

Bir sözlüğe yeni anahtar ve değer çiftleri ekleyebiliriz.

```py
# söz dizimi
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
dct['key5'] = 'value5'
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
person['job_title'] = 'Instructor'
person['skills'].append('HTML')
print(person)
```

### Sözlükteki Elemanları Değiştirme

Bir sözlükteki elemanları güncelleyebiliriz.

```py
# söz dizimi
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
dct['key1'] = 'value-one'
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
person['first_name'] = 'Eyob'
person['age'] = 252
```

### Sözlükte Anahtar Kontrolü

Bir anahtarın sözlükte bulunup bulunmadığını kontrol etmek için `in` operatörünü kullanırız.

```py
# söz dizimi
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
print('key2' in dct) # True
print('key5' in dct) # False
```

### Sözlükten Anahtar ve Değer Çiftlerini Kaldırma

- `pop(key)`: Belirtilen anahtar adına sahip elemanı kaldırır.
- `popitem()`: Son eklenen elemanı kaldırır.
- `del`: Belirtilen anahtar adına sahip elemanı siler.

```py
# söz dizimi
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
dct.pop('key1') # key1 elemanını kaldırır
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
dct.popitem() # son elemanı kaldırır
del dct['key2'] # key2 elemanını siler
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
person.pop('first_name')        # first_name elemanını kaldırır
person.popitem()                # address elemanını kaldırır
del person['is_married']        # is_married elemanını siler
```

### Sözlüğü Eleman Listesine Dönüştürme

`items()` metodu sözlüğü demetlerden (`tuple`) oluşan bir görünüme/listeye dönüştürür.

```py
# söz dizimi
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
print(dct.items()) # dict_items([('key1', 'value1'), ('key2', 'value2'), ('key3', 'value3'), ('key4', 'value4')])
```

### Sözlüğü Temizleme

Sözlükteki elemanları artık istemiyorsak `clear()` metodunu kullanarak temizleyebiliriz.

```py
# söz dizimi
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
print(dct.clear()) # None
```

### Sözlüğü Silme

Sözlüğü kullanmayacaksak `del` ile tamamen silebiliriz.

```py
# söz dizimi
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
del dct
```

### Sözlük Kopyalama

`copy()` metodunu kullanarak bir sözlüğü kopyalayabiliriz. `copy()` kullanarak orijinal sözlüğün değişmesini (mutasyonunu) önlemiş oluruz.

```py
# söz dizimi
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
dct_copy = dct.copy() # {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
```

### Sözlük Anahtarlarını Liste Olarak Alma

`keys()` metodu bir sözlüğün tüm anahtarlarını liste benzeri bir görünüm olarak verir.

```py
# söz dizimi
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
keys = dct.keys()
print(keys)     # dict_keys(['key1', 'key2', 'key3', 'key4'])
```

### Sözlük Değerlerini Liste Olarak Alma

`values()` metodu bir sözlüğün tüm değerlerini liste benzeri bir görünüm olarak verir.

```py
# söz dizimi
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
values = dct.values()
print(values)     # dict_values(['value1', 'value2', 'value3', 'value4'])
```

🌕 Harikasın! Artık sözlüklerin gücüyle donandın. 8. gün görevlerini tamamladın ve mükemmelliğe giden yolda 8 adım öne geçtin. Şimdi zihnin ve pratik becerilerin için biraz alıştırma yapma zamanı.

## 💻 Alıştırmalar: 8. Gün

1. `dog` adında boş bir sözlük oluşturun.
2. `dog` sözlüğüne `name`, `color`, `breed`, `legs`, `age` anahtarlarını ve değerlerini ekleyin.
3. `student` adında bir sözlük oluşturun ve sözlüğe anahtar olarak `first_name`, `last_name`, `gender`, `age`, `marital status`, `skills`, `country`, `city` ve `address` ekleyin.
4. `student` sözlüğünün uzunluğunu bulun.
5. `skills` değerini alın ve veri tipini kontrol edin; veri tipi `list` olmalıdır.
6. `skills` değerlerine bir veya iki yeni beceri ekleyerek güncelleyin.
7. Sözlüğün anahtarlarını bir liste olarak alın.
8. Sözlüğün değerlerini bir liste olarak alın.
9. `items()` metodunu kullanarak sözlüğü demetler (`tuple`) listesine dönüştürün.
10. Sözlükteki elemanlardan birini silin.
11. Sözlüklerden birini tamamen silin.

🎉 TEBRİKLER! 🎉

[<< 7. Gün](../07_Day_Sets/07_sets.md) | [9. Gün >>](../09_Day_Conditionals/09_conditionals.md)
