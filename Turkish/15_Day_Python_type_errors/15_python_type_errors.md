<div align="center">
  <h1> 30 Günde Python: 15. Gün - Python Hata Türleri</h1>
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

[<< 14. Gün](../14_Day_Higher_order_functions/14_higher_order_functions.md) | [16. Gün >>](../16_Day_Python_date_time/16_python_datetime.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 15. Gün](#-15-gün)
  - [Python Hata Türleri](#python-hata-türleri)
    - [SyntaxError](#syntaxerror)
    - [NameError](#nameerror)
    - [IndexError](#indexerror)
    - [ModuleNotFoundError](#modulenotfounderror)
    - [AttributeError](#attributeerror)
    - [KeyError](#keyerror)
    - [TypeError](#typeerror)
    - [ImportError](#importerror)
    - [ValueError](#valueerror)
    - [ZeroDivisionError](#zerodivisionerror)
  - [💻 Alıştırmalar: 15. Gün](#-alıştırmalar-15-gün)

# 📘 15. Gün

## Python Hata Türleri

Kod yazarken yazım hatası veya başka yaygın hatalar yapmamız oldukça doğaldır. Kodumuz çalışmadığında Python yorumlayıcısı, sorunun nerede meydana geldiğine ve hatanın türüne ilişkin bilgi içeren bir mesaj görüntüler. Ayrıca bazen olası bir çözüme dair önerilerde de bulunur. Programlama dillerindeki farklı hata türlerini anlamak, kodumuzdaki hataları hızlıca ayıklamamıza (*debug*) yardımcı olur ve yaptığımız işte bizi daha iyi hale getirir.

En yaygın hata türlerini tek tek inceleyelim. Öncelikle Python etkileşimli kabuğumuzu (*interactive shell*) açalım. Bilgisayarınızın terminaline gidin ve `'python'` yazın. Python etkileşimli kabuğu açılacaktır.

### SyntaxError

**Örnek 1: SyntaxError**

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> print 'hello world'
  File "<stdin>", line 1
    print 'hello world'
                      ^
SyntaxError: Missing parentheses in call to 'print'. Did you mean print('hello world')?
>>>
```

Gördüğünüz gibi karakter dizisini parantez içine almayı unuttuğumuz için bir söz dizimi hatası (`SyntaxError`) yaptık ve Python şimdiden çözümü öneriyor. Şimdi bunu düzeltelim.

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> print 'hello world'
  File "<stdin>", line 1
    print 'hello world'
                      ^
SyntaxError: Missing parentheses in call to 'print'. Did you mean print('hello world')?
>>> print('hello world')
hello world
>>>
```

Hata bir _SyntaxError_ idi. Düzeltmeden sonra kodumuz sorunsuz bir şekilde çalıştırıldı. Daha fazla hata türü görelim.

### NameError

**Örnek 1: NameError**

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> print(age)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'age' is not defined
>>>
```

Yukarıdaki mesajdan görebileceğiniz üzere `age` ismi tanımlanmamıştır. Evet, gerçekten de bir `age` değişkeni tanımlamadık ancak sanki tanımlamışız gibi onu yazdırmaya çalışıyorduk. Şimdi değişkeni tanımlayıp bir değer atayarak bu hatayı düzeltelim.

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> print(age)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'age' is not defined
>>> age = 25
>>> print(age)
25
>>>
```

Hatanın türü bir _NameError_ idi. Değişken adını tanımlayarak hatayı giderdik.

### IndexError

**Örnek 1: IndexError**

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> numbers = [1, 2, 3, 4, 5]
>>> numbers[5]
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
IndexError: list index out of range
>>>
```

Yukarıdaki örnekte Python bir _IndexError_ fırlattı çünkü listede yalnızca `0`'dan `4`'e kadar dizinler (indeksler) bulunmaktadır; dolayısıyla belirtilen indeks aralık dışındaydı.

### ModuleNotFoundError

**Örnek 1: ModuleNotFoundError**

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> import maths
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'maths'
>>>
```

Yukarıdaki örnekte `math` modülünün sonuna bilerek fazladan bir `s` harfi ekledim ve _ModuleNotFoundError_ hatası fırlatıldı. `math` sonundaki fazladan `s` harfini kaldırarak bunu düzeltelim.

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> import maths
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'maths'
>>> import math
>>>
```

Hatayı düzelttik; şimdi `math` modülündeki bazı fonksiyonları kullanalım.

### AttributeError

**Örnek 1: AttributeError**

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> import maths
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'maths'
>>> import math
>>> math.PI
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AttributeError: module 'math' has no attribute 'PI'
>>>
```

Gördüğünüz gibi yine bir hata yaptım! `math` modülünden `pi` yerine `PI` sabitini çağırmaya çalıştım. Bu işlem bir nitelik hatası (`AttributeError`) fırlattı; yani söz konusu niteliğin modül içinde mevcut olmadığı anlamına gelir. `PI` ifadesini `pi` olarak değiştirerek hatayı düzeltelim.

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> import maths
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'maths'
>>> import math
>>> math.PI
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AttributeError: module 'math' has no attribute 'PI'
>>> math.pi
3.141592653589793
>>>
```

Artık `math` modülünden `pi` sabitini çağırdığımızda beklediğimiz sonucu aldık.

### KeyError

**Örnek 1: KeyError**

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> users = {'name':'Asab', 'age':250, 'country':'Finland'}
>>> users['name']
'Asab'
>>> users['county']
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
KeyError: 'county'
>>>
```

Gördüğünüz gibi sözlük değerini almak için kullanılan anahtarda bir yazım hatası vardı. Dolayısıyla bu bir anahtar hatasıdır (`KeyError`) ve çözümü oldukça basittir. Hemen düzeltelim!

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> user = {'name':'Asab', 'age':250, 'country':'Finland'}
>>> user['name']
'Asab'
>>> user['county']
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
KeyError: 'county'
>>> user['country']
'Finland'
>>>
```

Hatayı ayıkladık, kodumuz çalıştı ve değeri elde ettik.

### TypeError

**Örnek 1: TypeError**

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> 4 + '3'
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: unsupported operand type(s) for +: 'int' and 'str'
>>>
```

Yukarıdaki örnekte, bir sayı ile bir karakter dizisini toplayamayacağımız için `TypeError` fırlatılmıştır. İlk çözüm, karakter dizisini `int` veya `float` türüne dönüştürmek olurdu. Başka bir çözüm ise sayıyı karakter dizisine dönüştürmek olurdu (bu durumda sonuç `'43'` olurdu). Biz ilk çözümü uygulayalım.

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> 4 + '3'
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: unsupported operand type(s) for +: 'int' and 'str'
>>> 4 + int('3')
7
>>> 4 + float('3')
7.0
>>>
```

Hata ortadan kalktı ve beklediğimiz sonucu aldık.

### ImportError

**Örnek 1: ImportError**

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> from math import power
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ImportError: cannot import name 'power' from 'math'
>>>
```

`math` modülünde `power` adında bir fonksiyon yoktur; bu fonksiyon farklı bir isimle, yani _pow_ olarak yer alır. Düzeltelim:

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> from math import power
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ImportError: cannot import name 'power' from 'math'
>>> from math import pow
>>> pow(2,3)
8.0
>>>
```

### ValueError

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> int('12a')
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: invalid literal for int() with base 10: '12a'
>>>
```

Bu durumda, içindeki `'a'` harfi nedeniyle verilen karakter dizisini bir sayıya dönüştüremeyiz.

### ZeroDivisionError

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> 1/0
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ZeroDivisionError: division by zero
>>>
```

Bir sayıyı sıfıra bölemeyiz.

Python hata türlerinden bazılarını ele aldık; bunlar hakkında daha fazlasını incelemek isterseniz Python hata türlerine ilişkin resmi Python dokümantasyonuna göz atabilirsiniz.
Hata türlerini okumakta iyiyseniz kodunuzdaki hataları hızla giderebilir ve aynı zamanda daha iyi bir programcı olursunuz.

🌕 Harika gidiyorsunuz! Mükemmelliğe giden yolun yarısını tamamladınız. Şimdi zihniniz ve kaslarınız için biraz egzersiz yapın.

## 💻 Alıştırmalar: 15. Gün

1. Python etkileşimli kabuğunuzu (*interactive shell*) açın ve bu bölümde ele alınan tüm örnekleri deneyin.

🎉 TEBRİKLER! 🎉

[<< 14. Gün](../14_Day_Higher_order_functions/14_higher_order_functions.md) | [16. Gün >>](../16_Day_Python_date_time/16_python_datetime.md)
