<div align="center">
  <h1> 30 Günde Python: 14. Gün - Üst Düzey Fonksiyonlar (Higher Order Functions)</h1>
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

[<< 13. Gün](../13_Day_List_comprehension/13_list_comprehension.md) | [15. Gün >>](../15_Day_Python_type_errors/15_python_type_errors.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 14. Gün](#-14-gün)
  - [Üst Düzey Fonksiyonlar (Higher Order Functions)](#üst-düzey-fonksiyonlar-higher-order-functions)
    - [Parametre Olarak Fonksiyon](#parametre-olarak-fonksiyon)
    - [Dönüş Değeri Olarak Fonksiyon](#dönüş-değeri-olarak-fonksiyon)
  - [Python Kapanışları (Closures)](#python-kapanışları-closures)
  - [Python Dekoratörleri (Decorators)](#python-dekoratörleri-decorators)
    - [Dekoratör Oluşturma](#dekoratör-oluşturma)
    - [Tek Bir Fonksiyona Birden Fazla Dekoratör Uygulama](#tek-bir-fonksiyona-birden-fazla-dekoratör-uygulama)
    - [Dekoratör Fonksiyonlarında Parametre Kabul Etme](#dekoratör-fonksiyonlarında-parametre-kabul-etme)
  - [Yerleşik Üst Düzey Fonksiyonlar](#yerleşik-üst-düzey-fonksiyonlar)
    - [Python - Map Fonksiyonu](#python---map-fonksiyonu)
    - [Python - Filter Fonksiyonu](#python---filter-fonksiyonu)
    - [Python - Reduce Fonksiyonu](#python---reduce-fonksiyonu)
  - [💻 Alıştırmalar: 14. Gün](#-alıştırmalar-14-gün)
    - [Alıştırmalar: Seviye 1](#alıştırmalar-seviye-1)
    - [Alıştırmalar: Seviye 2](#alıştırmalar-seviye-2)
    - [Alıştırmalar: Seviye 3](#alıştırmalar-seviye-3)

# 📘 14. Gün

## Üst Düzey Fonksiyonlar (Higher Order Functions)

Python'da fonksiyonlar birinci sınıf vatandaş (*first-class citizens*) olarak ele alınır; bu sayede fonksiyonlar üzerinde aşağıdaki işlemleri gerçekleştirebilirsiniz:

- Bir fonksiyon, parametre olarak bir veya daha fazla fonksiyon alabilir
- Bir fonksiyon, başka bir fonksiyonun sonucu olarak döndürülebilir
- Bir fonksiyon değiştirilebilir
- Bir fonksiyon bir değişkene atanabilir

Bu bölümde şunları ele alacağız:

1. Fonksiyonları parametre olarak işleme
2. Fonksiyonları başka fonksiyonlardan dönüş değeri olarak döndürme
3. Python kapanışlarını (*closures*) ve dekoratörlerini (*decorators*) kullanma

### Parametre Olarak Fonksiyon

```py
def sum_numbers(nums):  # normal fonksiyon
    return sum(nums)    # yerleşik sum fonksiyonunu kötüye kullanan hüzünlü bir fonksiyon :<

def higher_order_function(f, lst):  # parametre olarak fonksiyon
    summation = f(lst)
    return summation
result = higher_order_function(sum_numbers, [1, 2, 3, 4, 5])
print(result)       # 15
```

### Dönüş Değeri Olarak Fonksiyon

```py
def square(x):          # kare alma fonksiyonu
    return x ** 2

def cube(x):            # küp alma fonksiyonu
    return x ** 3

def absolute(x):        # mutlak değer fonksiyonu
    if x >= 0:
        return x
    else:
        return -(x)

def higher_order_function(type): # bir fonksiyon döndüren üst düzey fonksiyon
    if type == 'square':
        return square
    elif type == 'cube':
        return cube
    elif type == 'absolute':
        return absolute

result = higher_order_function('square')
print(result(3))       # 9
result = higher_order_function('cube')
print(result(3))       # 27
result = higher_order_function('absolute')
print(result(-3))      # 3
```

Yukarıdaki örnekte görebileceğiniz üzere, üst düzey fonksiyon kendisine aktarılan parametreye bağlı olarak farklı fonksiyonlar döndürmektedir.

## Python Kapanışları (Closures)

Python, iç içe tanımlanmış bir fonksiyonun kendisini çevreleyen dış fonksiyonun kapsamına (*outer scope*) erişmesine izin verir. Buna **Kapanış (*Closure*)** denir. Python'da kapanışların nasıl çalıştığına bir göz atalım. Python'da kapanış, kapsayıcı bir fonksiyonun içine başka bir fonksiyon yerleştirilmesi ve ardından bu iç fonksiyonun döndürülmesiyle oluşturulur. Aşağıdaki örneği inceleyin.

**Örnek:**

```py
def add_ten():
    ten = 10
    def add(num):
        return num + ten
    return add

closure_result = add_ten()
print(closure_result(5))  # 15
print(closure_result(10))  # 20
```

## Python Dekoratörleri (Decorators)

Dekoratör (*decorator*), Python'da kullanıcının mevcut bir nesnenin yapısını değiştirmeden ona yeni işlevsellik eklemesine olanak tanıyan bir tasarım desenidir. Dekoratörler genellikle süslemek (dekore etmek) istediğiniz fonksiyonun tanımından hemen önce çağrılır.

### Dekoratör Oluşturma

Bir dekoratör fonksiyonu oluşturmak için içinde bir sarmalayıcı (*wrapper*) iç fonksiyon barındıran dış bir fonksiyona ihtiyacımız vardır.

**Örnek:**

```py
# Normal fonksiyon
def greeting():
    return 'Welcome to Python'
def uppercase_decorator(function):
    def wrapper():
        func = function()
        make_uppercase = func.upper()
        return make_uppercase
    return wrapper
g = uppercase_decorator(greeting)
print(g())          # WELCOME TO PYTHON

## Şimdi yukarıdaki örneği bir dekoratör ile uygulayalım

'''Bu dekoratör fonksiyonu, parametre olarak
bir fonksiyon alan üst düzey bir fonksiyondur'''
def uppercase_decorator(function):
    def wrapper():
        func = function()
        make_uppercase = func.upper()
        return make_uppercase
    return wrapper
@uppercase_decorator
def greeting():
    return 'Welcome to Python'
print(greeting())   # WELCOME TO PYTHON

```

### Tek Bir Fonksiyona Birden Fazla Dekoratör Uygulama

```py

'''Bu dekoratör fonksiyonları, parametre olarak
fonksiyonlar alan üst düzey fonksiyonlardır'''

# Birinci dekoratör
def uppercase_decorator(function):
    def wrapper():
        func = function()
        make_uppercase = func.upper()
        return make_uppercase
    return wrapper

# İkinci dekoratör
def split_string_decorator(function):
    def wrapper():
        func = function()
        splitted_string = func.split()
        return splitted_string
    return wrapper

# Dekoratörler aşağıdan yukarıya doğru çalıştırılır
@split_string_decorator
@uppercase_decorator     # bu durumda dekoratörlerin sırası önemlidir - .upper() fonksiyonu listelerle çalışmaz
def greeting():
    return 'Welcome to Python'
print(greeting())   # ['WELCOME', 'TO', 'PYTHON']
```

### Dekoratör Fonksiyonlarında Parametre Kabul Etme

Çoğu zaman fonksiyonlarımızın parametre almasına ihtiyaç duyarız; bu nedenle parametre kabul eden bir dekoratör tanımlamamız gerekebilir.

```py
def decorator_with_parameters(function):
    def wrapper_accepting_parameters(para1, para2, para3):
        function(para1, para2, para3)
        print("I live in {}".format(para3))
    return wrapper_accepting_parameters

@decorator_with_parameters
def print_full_name(first_name, last_name, country):
    print("I am {} {}. I love to teach.".format(
        first_name, last_name))

print_full_name("Asabeneh", "Yetayeh",'Finland')
```

## Yerleşik Üst Düzey Fonksiyonlar

Bu kısımda ele alacağımız yerleşik üst düzey fonksiyonlardan bazıları _map()_, _filter_ ve _reduce_ fonksiyonlarıdır.
Lambda fonksiyonları parametre olarak aktarılabilir ve lambda fonksiyonlarının en iyi kullanım alanı `map`, `filter` ve `reduce` gibi fonksiyonlardır.

### Python - Map Fonksiyonu

`map()` fonksiyonu, parametre olarak bir fonksiyon ve bir yinelenebilir nesne (*iterable*) alan yerleşik bir fonksiyondur.

```py
    # söz dizimi
    map(function, iterable)
```

**Örnek: 1**

```py
numbers = [1, 2, 3, 4, 5] # yinelenebilir nesne (iterable)
def square(x):
    return x ** 2
numbers_squared = map(square, numbers)
print(list(numbers_squared))    # [1, 4, 9, 16, 25]
# Şimdi bunu bir lambda fonksiyonu ile uygulayalım
numbers_squared = map(lambda x : x ** 2, numbers)
print(list(numbers_squared))    # [1, 4, 9, 16, 25]
```

**Örnek: 2**

```py
numbers_str = ['1', '2', '3', '4', '5']  # yinelenebilir nesne (iterable)
numbers_int = map(int, numbers_str)
print(list(numbers_int))    # [1, 2, 3, 4, 5]
```

**Örnek: 3**

```py
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']  # yinelenebilir nesne (iterable)

def change_to_upper(name):
    return name.upper()

names_upper_cased = map(change_to_upper, names)
print(list(names_upper_cased))    # ['ASABENEH', 'LIDIYA', 'ERMIAS', 'ABRAHAM']

# Şimdi bunu bir lambda fonksiyonu ile uygulayalım
names_upper_cased = map(lambda name: name.upper(), names)
print(list(names_upper_cased))    # ['ASABENEH', 'LIDIYA', 'ERMIAS', 'ABRAHAM']
```

`map` fonksiyonunun asıl yaptığı şey bir liste üzerinde gezinmektir (*iterating*). Örneğin burada isimleri büyük harfe dönüştürür ve yeni bir liste döndürür.

### Python - Filter Fonksiyonu

`filter()` fonksiyonu, belirtilen yinelenebilir nesnenin (listenin) her bir elemanı için boolean (`True`/`False`) değer döndüren belirtilen fonksiyonu çağırır. Filtreleme ölçütünü karşılayan elemanları süzerek döndürür.

```py
    # söz dizimi
    filter(function, iterable)
```

**Örnek: 1**

```py
# Yalnızca çift sayıları filtreleyelim
numbers = [1, 2, 3, 4, 5]  # yinelenebilir nesne (iterable)

def is_even(num):
    if num % 2 == 0:
        return True
    return False

even_numbers = filter(is_even, numbers)
print(list(even_numbers))       # [2, 4]
```

**Örnek: 2**

```py
numbers = [1, 2, 3, 4, 5]  # yinelenebilir nesne (iterable)

def is_odd(num):
    if num % 2 != 0:
        return True
    return False

odd_numbers = filter(is_odd, numbers)
print(list(odd_numbers))       # [1, 3, 5]
```

```py
# Uzun isimleri filtreleyelim
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']  # yinelenebilir nesne (iterable)
def is_name_long(name):
    if len(name) > 7:
        return True
    return False

long_names = filter(is_name_long, names)
print(list(long_names))         # ['Asabeneh']
```

### Python - Reduce Fonksiyonu

_reduce()_ fonksiyonu `functools` modülünde tanımlanmıştır ve bu modülden içe aktarılmalıdır (`from functools import reduce`). Tıpkı `map` ve `filter` gibi iki parametre alır: bir fonksiyon ve bir yinelenebilir nesne. Ancak başka bir yinelenebilir nesne döndürmek yerine tek bir değer döndürür.

**Örnek: 1**

```py
numbers_str = ['1', '2', '3', '4', '5']  # yinelenebilir nesne (iterable)
def add_two_nums(x, y):
    return int(x) + int(y)

total = reduce(add_two_nums, numbers_str)
print(total)    # 15
```

## 💻 Alıştırmalar: 14. Gün

```py
countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
```

### Alıştırmalar: Seviye 1

1. `map`, `filter` ve `reduce` arasındaki farkı açıklayın.
2. Üst düzey fonksiyon (*higher order function*), kapanış (*closure*) ve dekoratör (*decorator*) arasındaki farkı açıklayın.
3. `map`, `filter` veya `reduce` fonksiyonlarından önce bir çağrı (geri çağırma) fonksiyonu tanımlayın, örneklere bakın.
4. `countries` listesindeki her bir ülkeyi yazdırmak için `for` döngüsü kullanın.
5. `names` listesindeki her bir ismi yazdırmak için `for` döngüsü kullanın.
6. `numbers` listesindeki her bir sayıyı yazdırmak için `for` döngüsü kullanın.

### Alıştırmalar: Seviye 2

1. `countries` listesindeki her bir ülkeyi büyük harfe dönüştürerek yeni bir liste oluşturmak için `map` kullanın.
2. `numbers` listesindeki her bir sayıyı karesine dönüştürerek yeni bir liste oluşturmak için `map` kullanın.
3. `names` listesindeki her bir ismi büyük harfe dönüştürmek için `map` kullanın.
4. İçinde `'land'` geçen ülkeleri filtrelemek için `filter` kullanın.
5. Tam olarak altı karakterden oluşan ülkeleri filtrelemek için `filter` kullanın.
6. Ülke listesinde altı ve daha fazla harf içeren ülkeleri filtrelemek için `filter` kullanın.
7. `'E'` harfi ile başlayan ülkeleri filtrelemek için `filter` kullanın.
8. İki veya daha fazla liste yineleyicisini zincirleyin (örneğin `arr.map(callback).filter(callback).reduce(callback)` mantığıyla).
9. Parametre olarak bir liste alan ve yalnızca string (karakter dizisi) türündeki elemanları içeren bir liste döndüren `get_string_lists` adlı bir fonksiyon tanımlayın.
10. `numbers` listesindeki tüm sayıların toplamını bulmak için `reduce` kullanın.
11. Tüm ülkeleri birleştirip `Estonia, Finland, Sweden, Denmark, Norway, and Iceland are north European countries` cümlesini üretmek için `reduce` kullanın.
12. Belirli bir ortak kalıba sahip ülkelerin listesini döndüren `categorize_countries` adlı bir fonksiyon tanımlayın (bu depodaki [ülkeler listesini](https://github.com/Asabeneh/30-Days-Of-Python/blob/master/data/countries.py) kullanabilirsiniz; örneğin `'land'`, `'ia'`, `'island'`, `'stan'`).
13. Anahtarların (*keys*) ülkelerin baş harflerini, değerlerin (*values*) ise o harfle başlayan ülke isimlerinin sayısını temsil ettiği bir sözlük döndüren bir fonksiyon oluşturun.
14. `data` klasöründeki ülkeler listesinden ilk on ülkenin listesini döndüren `get_first_ten_countries` fonksiyonunu tanımlayın.
15. Ülkeler listesindeki son on ülkeyi döndüren `get_last_ten_countries` fonksiyonunu tanımlayın.

### Alıştırmalar: Seviye 3

1. [countries_data.py](https://github.com/Asabeneh/30-Days-Of-Python/blob/master/data/countries-data.py) dosyasını kullanın ve aşağıdaki görevleri yerine getirin:
   - Ülkeleri isme, başkente ve nüfusa göre sıralayın.
   - Konuma göre en çok konuşulan on dili sıralayarak çıkarın.
   - En kalabalık on ülkeyi sıralayarak çıkarın.

🎉 TEBRİKLER! 🎉

[<< 13. Gün](../13_Day_List_comprehension/13_list_comprehension.md) | [15. Gün >>](../15_Day_Python_type_errors/15_python_type_errors.md)
