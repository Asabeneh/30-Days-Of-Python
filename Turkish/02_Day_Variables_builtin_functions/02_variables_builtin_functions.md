<div align="center">
  <h1> 30 Günde Python: 2. Gün - Değişkenler, Yerleşik Fonksiyonlar</h1>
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

[<< 1. Gün](../readme.md) | [3. Gün >>](../03_Day_Operators/03_operators.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 2. Gün](#-2-gün)
  - [Yerleşik Fonksiyonlar (Built-in Functions)](#yerleşik-fonksiyonlar-built-in-functions)
  - [Değişkenler (Variables)](#değişkenler-variables)
    - [Tek Satırda Birden Fazla Değişken Tanımlama](#tek-satırda-birden-fazla-değişken-tanımlama)
  - [Veri Tipleri (Data Types)](#veri-tipleri-data-types)
  - [Veri Tiplerini Kontrol Etme ve Tür Dönüşümü (Casting)](#veri-tiplerini-kontrol-etme-ve-tür-dönüşümü-casting)
  - [Sayılar (Numbers)](#sayılar-numbers)
  - [💻 Alıştırmalar - 2. Gün](#-alıştırmalar---2-gün)
    - [Alıştırmalar: Seviye 1](#alıştırmalar-seviye-1)
    - [Alıştırmalar: Seviye 2](#alıştırmalar-seviye-2)

# 📘 2. Gün

## Yerleşik Fonksiyonlar (Built-in Functions)

Python'da çok sayıda yerleşik (built-in) fonksiyon bulunur. Yerleşik fonksiyonlar her yerden doğrudan erişilebilir; yani herhangi bir modül içe aktarmadan (`import`) veya ek bir ayar yapmadan bu fonksiyonları kullanabilirsiniz. En sık kullanılan Python yerleşik fonksiyonlarından bazıları şunlardır: _print()_, _len()_, _type()_, _int()_, _float()_, _str()_, _input()_, _list()_, _dict()_, _min()_, _max()_, _sum()_, _sorted()_, _open()_, _file()_, _help()_ ve _dir()_. Aşağıdaki tabloda [Python dokümantasyonundan](https://docs.python.org/3/library/functions.html) alınmış kapsamlı yerleşik fonksiyonlar listesini görebilirsiniz.

![Yerleşik Fonksiyonlar](../../images/builtin-functions.png)

Şimdi Python kabuğunu (shell) açalım ve en yaygın yerleşik fonksiyonlardan bazılarını kullanmaya başlayalım.

![Yerleşik Fonksiyonlar Pratiği](../../images/builtin-functions_practice.png)

Farklı yerleşik fonksiyonları kullanarak biraz daha pratik yapalım:

![Help ve Dir Yerleşik Fonksiyonları](../../images/help_and_dir_builtin.png)

Yukarıdaki terminal görüntüsünde de görebileceğiniz gibi Python'un ayrılmış (özel) anahtar kelimeleri (*reserved words*) vardır. Değişken veya fonksiyon tanımlarken bu ayrılmış kelimeleri kullanamayız. Değişkenleri bir sonraki bölümde ele alacağız.

Artık yerleşik fonksiyonlara aşina olduğunuzu düşünüyorum. Biraz daha pratik yapıp bir sonraki bölüme geçelim.

![Min Max Sum](../../images/builtin-functional-final.png)

## Değişkenler (Variables)

Değişkenler, bilgisayar belleğinde veri saklar. Birçok programlama dilinde anımsatıcı (mnemonic) değişken isimleri kullanılması önerilir. Anımsatıcı değişken, kolayca hatırlanabilen ve neyi temsil ettiği anlaşılabilen değişken adıdır. Bir değişken, verinin tutulduğu bellek adresini işaret eder.
Değişken isimlendirirken başta rakam bulunmasına, özel karakterlere ve tire (`-`) işaretine izin verilmez. Bir değişken kısa bir isme (`x`, `y`, `z` gibi) sahip olabilir; ancak daha açıklayıcı isimler (`firstname`, `lastname`, `age`, `country`) kesinlikle tavsiye edilir.

Python Değişken İsimlendirme Kuralları:

- Bir değişken adı bir harfle veya alt çizgi (`_`) karakteriyle başlamalıdır.
- Bir değişken adı bir rakamla başlayamaz.
- Bir değişken adı yalnızca alfanümerik karakterler ve alt çizgi (`A-z`, `0-9` ve `_`) içerebilir.
- Değişken adları büyük/küçük harf duyarlıdır (`firstname`, `Firstname`, `FirstName` ve `FIRSTNAME` birbirinden farklı değişkenlerdir).

Geçerli değişken adlarına bazı örnekler:

```shell
firstname
lastname
age
country
city
first_name
last_name
capital_city
_if # ayrılmış bir kelimeyi değişken olarak kullanmak istersek
year_2021
year2021
current_year_2021
birth_year
num1
num2
```

Geçersiz değişken adları:

```shell
first-name
first@name
first$name
num-1
1num
```

Çoğu Python geliştiricisi tarafından benimsenmiş standart Python değişken isimlendirme stilini kullanacağız. Python geliştiricileri `snake_case` (yılan stili) isimlendirme kuralını kullanır. Birden fazla kelimeden oluşan bir değişken adında her kelimenin arasına alt çizgi koyarız (ör. `first_name`, `last_name`, `engine_rotation_speed`). Aşağıdaki örnek, standart değişken isimlendirmesine bir örnektir; değişken adı birden fazla kelimeden oluşuyorsa alt çizgi kullanılır.

Bir değişkene belirli bir veri tipi atadığımızda buna değişken tanımlama (variable declaration) denir. Örneğin aşağıda adım `first_name` değişkenine atanmıştır. Eşittir (`=`) işareti bir atama operatörüdür. Atama, veriyi değişkenin içinde saklamak anlamına gelir. Python'da eşittir işareti matematikteki gibi "eşitlik" anlamına gelmez.

_Örnek:_

```py
# Python'da Değişkenler
first_name = 'Asabeneh'
last_name = 'Yetayeh'
country = 'Finland'
city = 'Helsinki'
age = 250
is_married = True
skills = ['HTML', 'CSS', 'JS', 'React', 'Python']
person_info = {
   'firstname': 'Asabeneh',
   'lastname': 'Yetayeh',
   'country': 'Finland',
   'city': 'Helsinki'
   }
```

Şimdi _print()_ ve _len()_ yerleşik fonksiyonlarını kullanalım. `print` fonksiyonu sınırsız sayıda argüman alabilir. Argüman, fonksiyon parantezlerinin içine gönderebildiğimiz değerdir; aşağıdaki örneği inceleyin:

**Örnek:**

```py
print('Hello, World!') # 'Hello, World!' metni bir argümandır
print('Hello', ',', 'World', '!') # birden fazla argüman alabilir, burada dört argüman verilmiştir
print(len('Hello, World!')) # yalnızca tek bir argüman alır
```

Yukarıda tanımladığımız değişkenlerin değerlerini ve uzunluklarını yazdıralım:

**Örnek:**

```py
# Değişkenlerde saklanan değerleri yazdırma

print('First name:', first_name)
print('First name length:', len(first_name))
print('Last name: ', last_name)
print('Last name length: ', len(last_name))
print('Country: ', country)
print('City: ', city)
print('Age: ', age)
print('Married: ', is_married)
print('Skills: ', skills)
print('Person information: ', person_info)
```

### Tek Satırda Birden Fazla Değişken Tanımlama

Birden fazla değişken tek bir satırda da tanımlanabilir:

**Örnek:**

```py
first_name, last_name, country, age, is_married = 'Asabeneh', 'Yetayeh', 'Helsink', 250, True

print(first_name, last_name, country, age, is_married)
print('First name:', first_name)
print('Last name: ', last_name)
print('Country: ', country)
print('Age: ', age)
print('Married: ', is_married)
```

_input()_ yerleşik fonksiyonunu kullanarak kullanıcıdan girdi alabiliriz. Kullanıcıdan aldığımız verileri `first_name` ve `age` değişkenlerine atayalım:

**Örnek:**

```py
first_name = input('Adınız nedir: ')
age = input('Kaç yaşındasınız? ')

print(first_name)
print(age)
```

## Veri Tipleri (Data Types)

Python'da birçok farklı veri tipi vardır. Veri tipini belirlemek için yerleşik _type()_ fonksiyonunu kullanırız. Farklı veri tiplerini çok iyi anlamaya odaklanmanızı rica ediyorum. Programlama söz konusu olduğunda her şey veri tipleriyle ilgilidir. Veri tiplerini en başta tanıtmıştım ve tekrar karşımıza çıkıyor, çünkü her konu veri tipleriyle bağlantılıdır. İlerleyen bölümlerde her bir veri tipini ayrıntılı olarak inceleyeceğiz.

## Veri Tiplerini Kontrol Etme ve Tür Dönüşümü (Casting)

- Veri Tiplerini Kontrol Etme: Bir verinin veya değişkenin veri tipini kontrol etmek için _type()_ fonksiyonunu kullanırız.
  **Örnekler:**

```py
# Farklı Python veri tipleri
# Çeşitli veri tipleriyle değişkenler tanımlayalım

first_name = 'Asabeneh'     # str
last_name = 'Yetayeh'       # str
country = 'Finland'         # str
city = 'Helsinki'           # str
age = 250                   # int (gerçek yaşım değil, endişelenmeyin)

# Tipleri yazdırma
print(type('Asabeneh'))           # str
print(type(first_name))           # str
print(type(10))                   # int
print(type(3.14))                 # float
print(type(1 + 1j))               # complex
print(type(True))                 # bool
print(type([1, 2, 3, 4]))         # list
print(type({'name': 'Asabeneh'})) # dict
print(type((1, 2)))               # tuple
print(type(zip([1, 2], [3, 4])))  # zip
```

- Tür Dönüşümü (Casting): Bir veri tipini başka bir veri tipine dönüştürme işlemidir. Bunun için _int()_, _float()_, _str()_, _list()_, _set()_ gibi fonksiyonları kullanırız.
  Aritmetik işlemler yaparken metin (string) halindeki sayıların önce `int` veya `float` tipine dönüştürülmesi gerekir; aksi halde hata alırız. Bir sayıyı bir metinle birleştireceksek (concatenation), önce sayıyı metne (`str`) dönüştürmeliyiz. Metin birleştirme konusunu Karakter Dizileri (String) bölümünde detaylıca ele alacağız.

  **Örnekler:**

```py
# int -> float dönüşümü
num_int = 10
print('num_int', num_int)        # 10
num_float = float(num_int)
print('num_float:', num_float)   # 10.0

# float -> int dönüşümü
gravity = 9.81
print(int(gravity))              # 9

# int -> str dönüşümü
num_int = 10
print(num_int)                   # 10
num_str = str(num_int)
print(num_str)                   # '10'

# str -> int veya float dönüşümü
num_str = '10.6'
num_float = float(num_str)       # Önce metni ondalıklı sayıya (float) çevirin
num_int = int(num_float)         # Ardından ondalıklı sayıyı tam sayıya (int) çevirin
print('num_float', num_float)    # 10.6
print('num_int', num_int)        # 10

# str -> list dönüşümü
first_name = 'Asabeneh'
print(first_name)                # 'Asabeneh'
first_name_to_list = list(first_name)
print(first_name_to_list)        # ['A', 's', 'a', 'b', 'e', 'n', 'e', 'h']
```

## Sayılar (Numbers)

Python'daki sayısal veri tipleri:

1. Tam Sayılar (Integers): Negatif, sıfır ve pozitif tam sayılar
   Örnek:
   ... -3, -2, -1, 0, 1, 2, 3 ...

2. Ondalıklı Sayılar (Floating Point Numbers / Decimal numbers):
   Örnek:
   ... -3.5, -2.25, -1.0, 0.0, 1.1, 2.2, 3.5 ...

3. Karmaşık Sayılar (Complex Numbers):
   Örnek:
   1 + j, 2 + 4j, 1 - 1j

🌕 Harikasınız! 2. gün konularını da tamamladınız ve hedeflerinize iki adım daha yaklaştınız. Şimdi zihninizi ve becerilerinizi geliştirmek için biraz alıştırma yapma zamanı.

## 💻 Alıştırmalar - 2. Gün

### Alıştırmalar: Seviye 1

1. `30DaysOfPython` klasörünün içinde `day_2` adında bir klasör oluşturun. Bu klasörün içinde `variables.py` adında bir dosya oluşturun.
2. Dosyanın içine `'2. Gün: 30 Günde Python Programlama'` şeklinde bir Python yorum satırı yazın.
3. Bir `first_name` (ad) değişkeni tanımlayın ve ona bir değer atayın.
4. Bir `last_name` (soyad) değişkeni tanımlayın ve ona bir değer atayın.
5. Bir `full_name` (tam ad) değişkeni tanımlayın ve ona bir değer atayın.
6. Bir `country` (ülke) değişkeni tanımlayın ve ona bir değer atayın.
7. Bir `city` (şehir) değişkeni tanımlayın ve ona bir değer atayın.
8. Bir `age` (yaş) değişkeni tanımlayın ve ona bir değer atayın.
9. Bir `year` (yıl) değişkeni tanımlayın ve ona bir değer atayın.
10. Bir `is_married` değişkeni tanımlayın ve ona bir değer atayın.
11. Bir `is_true` değişkeni tanımlayın ve ona bir değer atayın.
12. Bir `is_light_on` değişkeni tanımlayın ve ona bir değer atayın.
13. Tek bir satırda birden fazla değişken tanımlayın.

### Alıştırmalar: Seviye 2

1. `type()` yerleşik fonksiyonunu kullanarak tüm değişkenlerinizin veri tipini kontrol edin.
2. _len()_ yerleşik fonksiyonunu kullanarak adınızın uzunluğunu bulun.
3. Adınızın uzunluğu ile soyadınızın uzunluğunu karşılaştırın.
4. `num_one` değişkenine `5`, `num_two` değişkenine `4` değerini atayın.
5. `num_one` ve `num_two` değerlerini toplayıp sonucu `total` değişkenine atayın.
6. `num_one` değerinden `num_two` değerini çıkarıp sonucu `diff` değişkenine atayın.
7. `num_two` ve `num_one` değerlerini çarpıp sonucu `product` değişkenine atayın.
8. `num_one` değerini `num_two` değerine bölüp sonucu `division` değişkenine atayın.
9. Mod alma (`%`) işlemini kullanarak `num_two` sayısının `num_one` sayısına bölümünden kalanı bulun ve `remainder` değişkenine atayın.
10. `num_one` üzeri `num_two` değerini hesaplayın ve `exp` değişkenine atayın.
11. `num_one` sayısının `num_two` sayısına tam sayı bölmesini (floor division) bulun ve `floor_division` değişkenine atayın.
12. Bir dairenin yarıçapı 30 metredir:
    1. Dairenin alanını hesaplayın ve sonucu `_area_of_circle_` adlı bir değişkene atayın.
    2. Dairenin çevresini hesaplayın ve sonucu `_circum_of_circle_` adlı bir değişkene atayın.
    3. Yarıçapı kullanıcıdan girdi (`input`) olarak alın ve alanı hesaplayın.
13. Kullanıcıdan ad, soyad, ülke ve yaş bilgilerini almak için yerleşik `input` fonksiyonunu kullanın ve değerleri ilgili değişken adlarına kaydedin.
14. Python'un ayrılmış anahtar kelimelerini (keywords) görmek için Python kabuğunda veya dosyanızda `help('keywords')` komutunu çalıştırın.

🎉 TEBRİKLER! 🎉

[<< 1. Gün](../readme.md) | [3. Gün >>](../03_Day_Operators/03_operators.md)
