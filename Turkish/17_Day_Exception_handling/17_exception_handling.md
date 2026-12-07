<div align="center">
  <h1> 30 Günde Python: 17. Gün - İstisna Yönetimi (Exception Handling)</h1>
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

[<< 16. Gün](../16_Day_Python_date_time/16_python_datetime.md) | [18. Gün >>](../18_Day_Regular_expressions/18_regular_expressions.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 17. Gün](#-17-gün)
  - [İstisna Yönetimi (Exception Handling)](#i̇stisna-yönetimi-exception-handling)
  - [Python'da Argümanları Paketleme ve Paket Açma (Packing and Unpacking)](#pythonda-argümanları-paketleme-ve-paket-açma-packing-and-unpacking)
    - [Paket Açma (Unpacking)](#paket-açma-unpacking)
      - [Listelerde Paket Açma](#listelerde-paket-açma)
      - [Sözlüklerde Paket Açma](#sözlüklerde-paket-açma)
    - [Paketleme (Packing)](#paketleme-packing)
      - [Listeleri Paketleme](#listeleri-paketleme)
      - [Sözlükleri Paketleme](#sözlükleri-paketleme)
  - [Python'da Yayma (Spreading)](#pythonda-yayma-spreading)
  - [Enumerate](#enumerate)
  - [Zip](#zip)
  - [💻 Alıştırmalar: 17. Gün](#-alıştırmalar-17-gün)

# 📘 17. Gün

## İstisna Yönetimi (Exception Handling)

Python, hataları zarif bir şekilde (*gracefully*) ele almak için _try_ ve _except_ bloklarını kullanır. Hatalardan zarif çıkış (veya zarif hata yönetimi) basit bir programlama yaklaşımıdır: bir program ciddi bir hata durumunu tespit eder ve bunun sonucunda kontrollü bir biçimde "zarifçe sonlanır". Çoğu zaman program, bu kontrollü çıkışın bir parçası olarak terminale veya günlüğe (*log*) açıklayıcı bir hata mesajı yazdırır; bu da uygulamamızı daha dayanıklı hale getirir. Bir istisnanın (*exception*) nedeni genellikle programın kendisinin dışındadır. Hatalı bir girdi, yanlış dosya adı, dosyanın bulunamaması veya arızalı bir giriş/çıkış (*I/O*) aygıtı istisnalara örnek olarak verilebilir. Hataların zarif bir şekilde yönetilmesi, uygulamalarımızın çökmesini önler.

Önceki bölümde farklı Python _hata_ türlerini incelemiştik. Programımızda _try_ ve _except_ kullanırsak bu bloklar içinde program çökmesine yol açan hatalar fırlatılmaz.

![Try ve Except](../../images/try_except.png)

```py
try:
    # işler yolunda giderse bu bloktaki kod çalışır
except:
    # işler ters giderse bu bloktaki kod çalışır
```

**Örnek:**

```py
try:
    print(10 + '5')
except:
    print('Something went wrong')
```

Yukarıdaki örnekte ikinci işlenen (*operand*) bir karakter dizisidir. Çalışmasını sağlamak için onu `float` veya `int` türüne dönüştürerek sayıyla toplayabilirdik. Ancak hiçbir değişiklik yapılmadığında ikinci blok olan _except_ çalıştırılacaktır.

**Örnek:**

```py
try:
    name = input('Enter your name:')
    year_born = input('Year you were born:')
    age = 2019 - year_born
    print(f'You are {name}. And your age is {age}.')
except:
    print('Something went wrong')
```

```sh
Something went wrong
```

Yukarıdaki örnekte `except` bloğu çalışacaktır ancak sorunun tam olarak ne olduğunu bilmiyoruz. Sorunu analiz etmek için `except` ile birlikte farklı hata türlerini kullanabiliriz.

Aşağıdaki örnekte program hatayı ele alacak ve aynı zamanda hangi tür hatanın oluştuğunu da bize söyleyecektir:

```py
try:
    name = input('Enter your name:')
    year_born = input('Year you were born:')
    age = 2019 - year_born
    print(f'You are {name}. And your age is {age}.')
except TypeError:
    print('Type error occured')
except ValueError:
    print('Value error occured')
except ZeroDivisionError:
    print('zero division error occured')
```

```sh
Enter your name:Asabeneh
Year you born:1920
Type error occured
```

Yukarıdaki kodda çıktı _TypeError_ olacaktır.
Şimdi ek bloklar (`else` ve `finally`) ekleyelim:

```py
try:
    name = input('Enter your name:')
    year_born = input('Year you born:')
    age = 2019 - int(year_born)
    print(f'You are {name}. And your age is {age}.')
except TypeError:
    print('Type error occur')
except ValueError:
    print('Value error occur')
except ZeroDivisionError:
    print('zero division error occur')
else:
    print('I usually run with the try block')
finally:
    print('I alway run.')
```

```sh
Enter your name:Asabeneh
Year you born:1920
You are Asabeneh. And your age is 99.
I usually run with the try block
I alway run.
```

Yukarıdaki kod aşağıdaki şekilde kısaltılabilir:

```py
try:
    name = input('Enter your name:')
    year_born = input('Year you born:')
    age = 2019 - int(year_born)
    print(f'You are {name}. And your age is {age}.')
except Exception as e:
    print(e)

```

## Python'da Argümanları Paketleme ve Paket Açma (Packing and Unpacking)

İki operatör kullanırız:

- Demetler (*tuples*) ve listeler için `*`
- Sözlükler (*dictionaries*) için `**`

Aşağıdaki örneği ele alalım. Fonksiyon yalnızca ayrı argümanlar almaktadır ancak elimizde bir liste vardır. Listenin paketini açarak (*unpack*) elemanlarını argümanlara dönüştürebiliriz.

### Paket Açma (Unpacking)

#### Listelerde Paket Açma

```py
def sum_of_five_nums(a, b, c, d, e):
    return a + b + c + d + e

lst = [1, 2, 3, 4, 5]
print(sum_of_five_nums(lst)) # TypeError: sum_of_five_nums() missing 4 required positional arguments: 'b', 'c', 'd', and 'e'
```

Bu kodu çalıştırdığımızda hata fırlatır; çünkü bu fonksiyon argüman olarak bir liste değil, ayrı sayılar beklemektedir. Şimdi listenin paketini açalım (*unpack/destructure*).

```py
def sum_of_five_nums(a, b, c, d, e):
    return a + b + c + d + e

lst = [1, 2, 3, 4, 5]
print(sum_of_five_nums(*lst))  # 15
```

Başlangıç ve bitiş değeri bekleyen yerleşik `range` fonksiyonunda da paket açma işlemini kullanabiliriz:

```py
numbers = range(2, 7)  # ayrı argümanlarla normal çağrı
print(list(numbers)) # [2, 3, 4, 5, 6]
args = [2, 7]
numbers = range(*args)  # bir listeden paketi açılmış argümanlarla çağrı
print(numbers)      # [2, 3, 4, 5, 6]

```

Bir liste veya demetin paketi şu şekilde de açılabilir:

```py
countries = ['Finland', 'Sweden', 'Norway', 'Denmark', 'Iceland']
fin, sw, nor, *rest = countries
print(fin, sw, nor, rest)   # Finland Sweden Norway ['Denmark', 'Iceland']
numbers = [1, 2, 3, 4, 5, 6, 7]
one, *middle, last = numbers
print(one, middle, last)      #  1 [2, 3, 4, 5, 6] 7
```

#### Sözlüklerde Paket Açma

```py
def unpacking_person_info(name, country, city, age):
    return f'{name} lives in {country}, {city}. He is {age} year old.'
dct = {'name':'Asabeneh', 'country':'Finland', 'city':'Helsinki', 'age':250}
print(unpacking_person_info(**dct)) # Asabeneh lives in Finland, Helsinki. He is 250 years old.
```

### Paketleme (Packing)

Bazen bir Python fonksiyonuna kaç adet argüman aktarılması gerektiğini önceden bilemeyiz. Fonksiyonumuzun sınırsız veya değişken sayıda argüman alabilmesini sağlamak için paketleme (*packing*) yöntemini kullanabiliriz.

#### Listeleri Paketleme

```py
def sum_all(*args):
    s = 0
    for i in args:
        s += i
    return s
print(sum_all(1, 2, 3))             # 6
print(sum_all(1, 2, 3, 4, 5, 6, 7)) # 28
```

#### Sözlükleri Paketleme

```py
def packing_person_info(**kwargs):
    # kwargs türünü kontrol edelim; dict (sözlük) türündedir
    # print(type(kwargs))
    # Sözlük elemanlarını yazdırma
    for key in kwargs:
        print(f"{key} = {kwargs[key]}")
    return kwargs

print(packing_person_info(name="Asabeneh",
      country="Finland", city="Helsinki", age=250))
```

```sh
name = Asabeneh
country = Finland
city = Helsinki
age = 250
{'name': 'Asabeneh', 'country': 'Finland', 'city': 'Helsinki', 'age': 250}
```

## Python'da Yayma (Spreading)

JavaScript'te olduğu gibi Python'da da yayma (*spreading*) işlemi mümkündür. Aşağıdaki örnekte bunu inceleyelim:

```py
lst_one = [1, 2, 3]
lst_two = [4, 5, 6, 7]
lst = [0, *lst_one, *lst_two]
print(lst)          # [0, 1, 2, 3, 4, 5, 6, 7]
country_lst_one = ['Finland', 'Sweden', 'Norway']
country_lst_two = ['Denmark', 'Iceland']
nordic_countries = [*country_lst_one, *country_lst_two]
print(nordic_countries)  # ['Finland', 'Sweden', 'Norway', 'Denmark', 'Iceland']
```

## Enumerate

Bir listenin dizinleriyle (indeksleriyle) ilgileniyorsak listedeki her bir elemanın dizinini almak için yerleşik _enumerate_ fonksiyonunu kullanırız.

```py
for index, item in enumerate([20, 30, 40]):
    print(index, item)
```

```py
countries = ['Finland', 'Sweden', 'Norway', 'Denmark', 'Iceland']
for index, i in enumerate(countries):
    if i == 'Finland':
        print(f'The country {i} has been found at index {index}')
```

```sh
The country Finland has been found at index 0.
```

## Zip

Bazen listeler üzerinde döngü kurarken onları birleştirmek isteriz. Aşağıdaki örneğe bakın:

```py
fruits = ['banana', 'orange', 'mango', 'lemon', 'lime']                    
vegetables = ['Tomato', 'Potato', 'Cabbage','Onion', 'Carrot']
fruits_and_veges = []
for f, v in zip(fruits, vegetables):
    fruits_and_veges.append({'fruit':f, 'veg':v})

print(fruits_and_veges)
```

```sh
[{'fruit': 'banana', 'veg': 'Tomato'}, {'fruit': 'orange', 'veg': 'Potato'}, {'fruit': 'mango', 'veg': 'Cabbage'}, {'fruit': 'lemon', 'veg': 'Onion'}, {'fruit': 'lime', 'veg': 'Carrot'}]
```

🌕 Çok kararlısınız! Mükemmelliğe giden yolda 17 adım ileridesiniz. Şimdi zihniniz ve kaslarınız için biraz egzersiz yapın.

## 💻 Alıştırmalar: 17. Gün

1. `names = ['Finland', 'Sweden', 'Norway','Denmark','Iceland', 'Estonia','Russia']`. İlk beş ülkenin paketini açarak `nordic_countries` değişkeninde, `Estonia` ve `Russia` değerlerini ise sırasıyla `es` ve `ru` değişkenlerinde saklayın.

🎉 TEBRİKLER! 🎉

[<< 16. Gün](../16_Day_Python_date_time/16_python_datetime.md) | [18. Gün >>](../18_Day_Regular_expressions/18_regular_expressions.md)
