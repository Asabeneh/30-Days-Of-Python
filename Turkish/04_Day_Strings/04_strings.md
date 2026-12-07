<div align="center">
  <h1> 30 Günde Python: 4. Gün - Karakter Dizileri (Strings)</h1>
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

[<< 3. Gün](../03_Day_Operators/03_operators.md) | [5. Gün >>](../05_Day_Lists/05_lists.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 4. Gün](#-4-gün)
  - [Karakter Dizileri (Strings)](#karakter-dizileri-strings)
    - [Karakter Dizisi Oluşturma](#karakter-dizisi-oluşturma)
    - [Karakter Dizisi Birleştirme (Concatenation)](#karakter-dizisi-birleştirme-concatenation)
    - [Karakter Dizilerinde Kaçış Dizileri (Escape Sequences)](#karakter-dizilerinde-kaçış-dizileri-escape-sequences)
    - [Karakter Dizisi Biçimlendirme (String Formatting)](#karakter-dizisi-biçimlendirme-string-formatting)
      - [Eski Stil Biçimlendirme (% Operatörü)](#eski-stil-biçimlendirme--operatörü)
      - [Yeni Stil Biçimlendirme (str.format)](#yeni-stil-biçimlendirme-strformat)
      - [String İnterpolasyonu / f-Strings (Python 3.6+)](#string-i̇nterpolasyonu--f-strings-python-36)
    - [Karakter Dizilerinin Karakter Dizilimi Olarak Kullanımı](#karakter-dizilerinin-karakter-dizilimi-olarak-kullanımı)
      - [Karakterleri Paketinden Çıkarma (Unpacking)](#karakterleri-paketinden-çıkarma-unpacking)
      - [Dizin (Index) ile Karakterlere Erişme](#dizin-index-ile-karakterlere-erişme)
      - [Karakter Dizilerini Dilimleme (Slicing)](#karakter-dizilerini-dilimleme-slicing)
      - [Karakter Dizisini Ters Çevirme](#karakter-dizisini-ters-çevirme)
      - [Dilimleme Sırasında Karakter Atlama](#dilimleme-sırasında-karakter-atlama)
    - [Karakter Dizisi Metotları (String Methods)](#karakter-dizisi-metotları-string-methods)
  - [💻 Alıştırmalar - 4. Gün](#-alıştırmalar---4-gün)

# 📘 4. Gün

## Karakter Dizileri (Strings)

Metinler birer karakter dizisi (`string`) veri tipidir. Metin olarak yazılan her türlü veri bir karakter dizisidir. Tek tırnak, çift tırnak veya üç tırnak içine alınan tüm veriler karakter dizisidir. Karakter dizisi veri tipleriyle çalışmak için çeşitli string metotları ve yerleşik fonksiyonlar vardır. Bir karakter dizisinin uzunluğunu kontrol etmek için `len()` fonksiyonunu kullanırız.

### Karakter Dizisi Oluşturma

```py
letter = 'P'                # Bir string tek bir karakterden veya bir metin bütününden oluşabilir
print(letter)               # P
print(len(letter))          # 1
greeting = 'Hello, World!'  # String tek veya çift tırnak kullanılarak oluşturulabilir, "Hello, World!"
print(greeting)             # Hello, World!
print(len(greeting))        # 13
sentence = "I hope you are enjoying 30 days of Python Challenge"
print(sentence)
```

Çok satırlı karakter dizileri, üç tek tırnak (`'''`) veya üç çift tırnak (`"""`) kullanılarak oluşturulur. Aşağıdaki örneğe bakın.

```py
multiline_string = '''I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python.'''
print(multiline_string)

# Aynı işlemi yapmanın başka bir yolu
multiline_string = """I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python."""
print(multiline_string)
```

### Karakter Dizisi Birleştirme (Concatenation)

Karakter dizilerini birbirine bağlayabiliriz. Karakter dizilerini birleştirmeye veya birbirine eklemeye birleştirme (`concatenation`) denir. Aşağıdaki örneğe bakın:

```py
first_name = 'Asabeneh'
last_name = 'Yetayeh'
space = ' '
full_name = first_name  +  space + last_name
print(full_name) # Asabeneh Yetayeh
# len() yerleşik fonksiyonu ile bir stringin uzunluğunu kontrol etme
print(len(first_name))  # 8
print(len(last_name))   # 7
print(len(first_name) > len(last_name)) # True
print(len(full_name)) # 16
```

### Karakter Dizilerinde Kaçış Dizileri (Escape Sequences)

Python'da ve diğer programlama dillerinde `\` işaretini takip eden karakterler bir kaçış dizisi (`escape sequence`) oluşturur. En yaygın kaçış karakterlerine bakalım:

- `\n`: Yeni satır (new line)
- `\t`: Sekme (Tab - 8 boşluk anlamına gelir)
- `\\`: Ters eğik çizgi (Backslash)
- `\'`: Tek tırnak (`'`)
- `\"`: Çift tırnak (`"`)

Şimdi yukarıdaki kaçış dizilerinin kullanımını örneklerle görelim.

```py
print('I hope everyone is enjoying the Python Challenge.\nAre you ?') # satır sonu / alt satıra geçme
print('Days\tTopics\tExercises') # sekme boşluğu (tab) ekleme
print('Day 1\t5\t5')
print('Day 2\t6\t20')
print('Day 3\t5\t23')
print('Day 4\t1\t35')
print('This is a backslash  symbol (\\)') # Ters eğik çizgi yazdırmak için
print('In every programming language it starts with \"Hello, World!\"') # Tek tırnak içinde çift tırnak yazdırmak için

# çıktı
I hope everyone is enjoying the Python Challenge.
Are you ?
Days  Topics  Exercises
Day 1	5	    5
Day 2	6	    20
Day 3	5	    23
Day 4	1	    35
This is a backslash  symbol (\)
In every programming language it starts with "Hello, World!"
```

### Karakter Dizisi Biçimlendirme (String Formatting)

#### Eski Stil Biçimlendirme (% Operatörü)

Python'da karakter dizilerini biçimlendirmenin birçok yolu vardır. Bu bölümde bunlardan bazılarını ele alacağız.
`%` operatörü, bir demet (`tuple` - sabit boyutlu liste) içindeki değişkenleri, normal metin ile birlikte `"%s"`, `"%d"`, `"%f"`, `"%.<small>basamak sayısı</small>f"` gibi özel biçim belirteçleri içeren bir biçimlendirme karakter dizisiyle birleştirmek için kullanılır.

- `%s` - Karakter dizisi (veya sayılar gibi string temsili olan herhangi bir nesne)
- `%d` - Tam sayılar (`int`)
- `%f` - Ondalıklı sayılar (`float`)
- `"%.<small>basamak sayısı</small>f"` - Sabit ondalık hassasiyetine sahip ondalıklı sayılar

```py
# Yalnızca stringler
first_name = 'Asabeneh'
last_name = 'Yetayeh'
language = 'Python'
formated_string = 'I am %s %s. I teach %s' %(first_name, last_name, language)
print(formated_string)

# Stringler ve sayılar
radius = 10
pi = 3.14
area = pi * radius ** 2
formated_string = 'The area of circle with a radius %d is %.2f.' %(radius, area) # 2, noktadan sonraki 2 anlamlı basamağı ifade eder

python_libraries = ['Django', 'Flask', 'NumPy', 'Matplotlib','Pandas']
formated_string = 'The following are python libraries:%s' % (python_libraries)
print(formated_string) # "The following are python libraries:['Django', 'Flask', 'NumPy', 'Matplotlib','Pandas']"
```

#### Yeni Stil Biçimlendirme (str.format)

Bu biçimlendirme yöntemi Python 3 sürümüyle birlikte eklenmiştir.

```py
first_name = 'Asabeneh'
last_name = 'Yetayeh'
language = 'Python'
formated_string = 'I am {} {}. I teach {}'.format(first_name, last_name, language)
print(formated_string)
a = 4
b = 3

print('{} + {} = {}'.format(a, b, a + b))
print('{} - {} = {}'.format(a, b, a - b))
print('{} * {} = {}'.format(a, b, a * b))
print('{} / {} = {:.2f}'.format(a, b, a / b)) # noktadan sonra iki basamak ile sınırlar
print('{} % {} = {}'.format(a, b, a % b))
print('{} // {} = {}'.format(a, b, a // b))
print('{} ** {} = {}'.format(a, b, a ** b))

# çıktı
4 + 3 = 7
4 - 3 = 1
4 * 3 = 12
4 / 3 = 1.33
4 % 3 = 1
4 // 3 = 1
4 ** 3 = 64

# Stringler ve sayılar
radius = 10
pi = 3.14
area = pi * radius ** 2
formated_string = 'The area of a circle with a radius {} is {:.2f}.'.format(radius, area) # noktadan sonra 2 basamak
print(formated_string)
```

#### String İnterpolasyonu / f-Strings (Python 3.6+)

Bir diğer yeni karakter dizisi biçimlendirme yöntemi de string interpolasyonu, yani `f-strings` yapısıdır. Karakter dizileri `f` ile başlar ve verileri doğrudan ilgili konumlara yerleştirebiliriz.

```py
a = 4
b = 3
print(f'{a} + {b} = {a +b}')
print(f'{a} - {b} = {a - b}')
print(f'{a} * {b} = {a * b}')
print(f'{a} / {b} = {a / b:.2f}')
print(f'{a} % {b} = {a % b}')
print(f'{a} // {b} = {a // b}')
print(f'{a} ** {b} = {a ** b}')
```

### Karakter Dizilerinin Karakter Dizilimi Olarak Kullanımı

Python karakter dizileri birer karakter dizilimidir (`sequence`) ve temel erişim yöntemlerini Python'daki diğer sıralı nesne dizilimleri olan listeler (`list`) ve demetler (`tuple`) ile paylaşır. Karakter dizilerinden tek tek karakterleri (veya herhangi bir dizilimden tekil elemanları) çıkarmanın en basit yolu, bunları ilgili değişkenlere açmaktır (`unpacking`).

#### Karakterleri Paketinden Çıkarma (Unpacking)

```py
language = 'Python'
a,b,c,d,e,f = language # dizilimdeki karakterleri değişkenlere açma
print(a) # P
print(b) # y
print(c) # t
print(d) # h
print(e) # o
print(f) # n
```

#### Dizin (Index) ile Karakterlere Erişme

Programlamada sayma işlemi sıfırdan (`0`) başlar. Bu nedenle bir karakter dizisinin ilk harfi sıfırıncı dizinde (`0`), son harfi ise karakter dizisinin uzunluğunun bir eksiğindedir (`len - 1`).

![Karakter Dizisi İndeksi](../../images/string_index.png)

```py
language = 'Python'
first_letter = language[0]
print(first_letter) # P
second_letter = language[1]
print(second_letter) # y
last_index = len(language) - 1
last_letter = language[last_index]
print(last_letter) # n
```

Sağ uçtan (sondan) başlamak istersek negatif indeksleme kullanabiliriz. `-1` son dizindir.

```py
language = 'Python'
last_letter = language[-1]
print(last_letter) # n
second_last = language[-2]
print(second_last) # o
```

#### Karakter Dizilerini Dilimleme (Slicing)

Python'da karakter dizilerini alt dizilere (`substring`) dilimleyebiliriz.

```py
language = 'Python'
first_three = language[0:3] # 0. indeksten başlar ve 3'e kadar gider ama 3 dahil değildir
print(first_three) # Pyt
last_three = language[3:6]
print(last_three) # hon
# Başka bir yol
last_three = language[-3:]
print(last_three)   # hon
last_three = language[3:]
print(last_three)   # hon
```

#### Karakter Dizisini Ters Çevirme

Python'da karakter dizilerini kolayca ters çevirebiliriz.

```py
greeting = 'Hello, World!'
print(greeting[::-1]) # !dlroW ,olleH
```

#### Dilimleme Sırasında Karakter Atlama

Dilimleme sırasında adım (`step`) argümanı vererek karakterleri atlamak mümkündür.

```py
language = 'Python'
pto = language[0:6:2] #
print(pto) # Pto
```

### Karakter Dizisi Metotları (String Methods)

Karakter dizilerini biçimlendirmemizi sağlayan birçok string metodu vardır. Aşağıdaki örneklerde bazı string metotlarını inceleyebilirsiniz:

- `capitalize()`: Karakter dizisinin ilk karakterini büyük harfe dönüştürür.

```py
challenge = 'thirty days of python'
print(challenge.capitalize()) # 'Thirty days of python'
```

- `count()`: Alt dizinin karakter dizisi içinde kaç kez geçtiğini döndürür; `count(substring, start=.., end=..)`. `start` saymaya başlanacak dizin, `end` ise saymanın biteceği son dizindir.

```py
challenge = 'thirty days of python'
print(challenge.count('y')) # 3
print(challenge.count('y', 7, 14)) # 1, 
print(challenge.count('th')) # 2
```

- `endswith()`: Bir karakter dizisinin belirtilen son ek ile bitip bitmediğini kontrol eder.

```py
challenge = 'thirty days of python'
print(challenge.endswith('on'))   # True
print(challenge.endswith('tion')) # False
```

- `expandtabs()`: Sekme (`\t`) karakterini boşluklarla değiştirir; varsayılan sekme boyutu 8'dir. Sekme boyutunu argüman olarak alır.

```py
challenge = 'thirty\tdays\tof\tpython'
print(challenge.expandtabs())   # 'thirty  days    of      python'
print(challenge.expandtabs(10)) # 'thirty    days      of        python'
```

- `find()`: Bir alt dizinin ilk geçtiği yerin dizinini döndürür, bulunamazsa `-1` döndürür.

```py
challenge = 'thirty days of python'
print(challenge.find('y'))  # 5
print(challenge.find('th')) # 0
```

- `rfind()`: Bir alt dizinin son geçtiği yerin dizinini döndürür, bulunamazsa `-1` döndürür.

```py
challenge = 'thirty days of python'
print(challenge.rfind('y'))  # 16
print(challenge.rfind('th')) # 17
```

- `format()`: Karakter dizisini daha düzenli bir çıktıya biçimlendirir.  
  String biçimlendirme hakkında daha fazla bilgi için bu [bağlantıyı](https://www.programiz.com/python-programming/methods/string/format) inceleyebilirsiniz.

```py
first_name = 'Asabeneh'
last_name = 'Yetayeh'
age = 250
job = 'teacher'
country = 'Finland'
sentence = 'I am {} {}. I am a {}. I am {} years old. I live in {}.'.format(first_name, last_name, job, age, country)
print(sentence) # I am Asabeneh Yetayeh. I am 250 years old. I am a teacher. I live in Finland.

radius = 10
pi = 3.14
area = pi * radius ** 2
result = 'The area of a circle with radius {} is {}'.format(str(radius), str(area))
print(result) # The area of a circle with radius 10 is 314
```

- `index()`: Bir alt dizinin en düşük (ilk) dizinini döndürür; ek argümanlar başlangıç ve bitiş dizinlerini belirtir (varsayılan `0` ve karakter dizisi uzunluğu - 1). Alt dizi bulunamazsa `ValueError` hatası fırlatır.

```py
challenge = 'thirty days of python'
sub_string = 'da'
print(challenge.index(sub_string))  # 7
print(challenge.index(sub_string, 9)) # hata (ValueError)
```

- `rindex()`: Bir alt dizinin en yüksek (son) dizinini döndürür; ek argümanlar başlangıç ve bitiş dizinlerini belirtir (varsayılan `0` ve karakter dizisi uzunluğu - 1).

```py
challenge = 'thirty days of python'
sub_string = 'da'
print(challenge.rindex(sub_string))  # 7
print(challenge.rindex(sub_string, 9)) # hata (ValueError)
print(challenge.rindex('on', 8)) # 19
```

- `isalnum()`: Alfanümerik (harf ve rakam) karakter kontrolü yapar.

```py
challenge = 'ThirtyDaysPython'
print(challenge.isalnum()) # True

challenge = '30DaysPython'
print(challenge.isalnum()) # True

challenge = 'thirty days of python'
print(challenge.isalnum()) # False, boşluk alfanümerik bir karakter değildir

challenge = 'thirty days of python 2019'
print(challenge.isalnum()) # False
```

- `isalpha()`: Tüm karakterlerin alfabe harfleri (`a-z` ve `A-Z`) olup olmadığını kontrol eder.

```py
challenge = 'thirty days of python'
print(challenge.isalpha()) # False, boşluk yine harf dışıdır
challenge = 'ThirtyDaysPython'
print(challenge.isalpha()) # True
num = '123'
print(num.isalpha())      # False
```

- `isdecimal()`: Bir karakter dizisindeki tüm karakterlerin ondalık rakam (`0-9`) olup olmadığını kontrol eder.

```py
challenge = 'thirty days of python'
print(challenge.isdecimal())  # False
challenge = '123'
print(challenge.isdecimal())  # True
challenge = '\u00B2'
print(challenge.isdigit())   # True 
challenge = '12 3'
print(challenge.isdecimal())  # False, boşluğa izin verilmez
```

- `isdigit()`: Bir karakter dizisindeki tüm karakterlerin sayı (0-9 ve diğer bazı Unicode sayı karakterleri) olup olmadığını kontrol eder.

```py
challenge = 'Thirty'
print(challenge.isdigit()) # False
challenge = '30'
print(challenge.isdigit())   # True
challenge = '\u00B2'
print(challenge.isdigit())   # True
```

- `isnumeric()`: Bir karakter dizisindeki tüm karakterlerin sayı veya sayı ile ilişkili olup olmadığını kontrol eder (tıpkı `isdigit()` gibidir, sadece `½` gibi daha fazla sembolü kabul eder).

```py
num = '10'
print(num.isnumeric()) # True
num = '\u00BD' # ½
print(num.isnumeric()) # True
num = '10.5'
print(num.isnumeric()) # False
```

- `isidentifier()`: Geçerli bir tanımlayıcı (identifier) olup olmadığını kontrol eder; yani bir karakter dizisinin geçerli bir değişken adı olup olamayacağını denetler.

```py
challenge = '30DaysOfPython'
print(challenge.isidentifier()) # False, çünkü bir sayı ile başlıyor
challenge = 'thirty_days_of_python'
print(challenge.isidentifier()) # True
```

- `islower()`: Karakter dizisindeki tüm alfabe karakterlerinin küçük harf olup olmadığını kontrol eder.

```py
challenge = 'thirty days of python'
print(challenge.islower()) # True
challenge = 'Thirty days of python'
print(challenge.islower()) # False
```

- `isupper()`: Karakter dizisindeki tüm alfabe karakterlerinin büyük harf olup olmadığını kontrol eder.

```py
challenge = 'thirty days of python'
print(challenge.isupper()) #  False
challenge = 'THIRTY DAYS OF PYTHON'
print(challenge.isupper()) # True
```

- `join()`: Birleştirilmiş bir karakter dizisi döndürür.

```py
web_tech = ['HTML', 'CSS', 'JavaScript', 'React']
result = ' '.join(web_tech)
print(result) # 'HTML CSS JavaScript React'
```

```py
web_tech = ['HTML', 'CSS', 'JavaScript', 'React']
result = '# '.join(web_tech)
print(result) # 'HTML# CSS# JavaScript# React'
```

- `strip()`: Karakter dizisinin başından ve sonundan belirtilen tüm karakterleri kaldırır.

```py
challenge = 'thirty days of pythoonnn'
print(challenge.strip('noth')) # 'irty days of py'
```

- `replace()`: Alt diziyi verilen yeni bir karakter dizisiyle değiştirir.

```py
challenge = 'thirty days of python'
print(challenge.replace('python', 'coding')) # 'thirty days of coding'
```

- `split()`: Karakter dizisini, verilen bir ayırıcıyı veya boşluğu kullanarak böler.

```py
challenge = 'thirty days of python'
print(challenge.split()) # ['thirty', 'days', 'of', 'python']
challenge = 'thirty, days, of, python'
print(challenge.split(', ')) # ['thirty', 'days', 'of', 'python']
```

- `title()`: Başlık düzeninde (her kelimenin ilk harfi büyük) bir karakter dizisi döndürür.

```py
challenge = 'thirty days of python'
print(challenge.title()) # Thirty Days Of Python
```

- `swapcase()`: Tüm büyük harfleri küçük harfe, tüm küçük harfleri de büyük harfe dönüştürür.

```py
challenge = 'thirty days of python'
print(challenge.swapcase())   # THIRTY DAYS OF PYTHON
challenge = 'Thirty Days Of Python'
print(challenge.swapcase())  # tHIRTY dAYS oF pYTHON
```

- `startswith()`: Karakter dizisinin belirtilen alt diziyle başlayıp başlamadığını kontrol eder.

```py
challenge = 'thirty days of python'
print(challenge.startswith('thirty')) # True

challenge = '30 days of python'
print(challenge.startswith('thirty')) # False
```

🌕 Harika bir insansın ve olağanüstü bir potansiyele sahipsin. 4. gün görevlerini tamamladın ve mükemmelliğe giden yolda dört adım öne geçtin. Şimdi zihnin ve pratik becerilerin için biraz alıştırma yapma zamanı.

## 💻 Alıştırmalar - 4. Gün

1. `'Thirty'`, `'Days'`, `'Of'`, `'Python'` karakter dizilerini birleştirerek tek bir karakter dizisi olan `'Thirty Days Of Python'` çıktısını elde edin.
2. `'Coding'`, `'For'`, `'All'` karakter dizilerini birleştirerek tek bir karakter dizisi olan `'Coding For All'` çıktısını elde edin.
3. `company` adında bir değişken tanımlayın ve başlangıç değeri olarak `"Coding For All"` atayın.
4. `company` değişkenini `print()` kullanarak yazdırın.
5. `company` karakter dizisinin uzunluğunu `len()` metodunu ve `print()` fonksiyonunu kullanarak yazdırın.
6. `upper()` metodunu kullanarak tüm karakterleri büyük harfe dönüştürün.
7. `lower()` metodunu kullanarak tüm karakterleri küçük harfe dönüştürün.
8. `Coding For All` karakter dizisinin değerini biçimlendirmek için `capitalize()`, `title()`, `swapcase()` metotlarını kullanın.
9. `Coding For All` karakter dizisinin ilk kelimesini kesip çıkarın (dilimleyin).
10. `Coding For All` karakter dizisinin `Coding` kelimesini içerip içermediğini `index`, `find` veya diğer metotları kullanarak kontrol edin.
11. `'Coding For All'` karakter dizisindeki `Coding` kelimesini `Python` ile değiştirin.
12. `replace` metodunu veya diğer metotları kullanarak `"Python for Everyone"` ifadesini `"Python for All"` olarak değiştirin.
13. `'Coding For All'` karakter dizisini ayırıcı olarak boşluk kullanarak bölün (`split()`).
14. `"Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"` karakter dizisini virgülden bölün.
15. `Coding For All` karakter dizisinde `0` dizinindeki karakter nedir?
16. `Coding For All` karakter dizisinin son dizini nedir?
17. `"Coding For All"` karakter dizisinde `10` dizininde hangi karakter vardır?
18. `'Python For Everyone'` adı için bir kısaltma (akronim) oluşturun.
19. `'Coding For All'` adı için bir kısaltma (akronim) oluşturun.
20. `Coding For All` içinde `C` harfinin ilk geçtiği konumu belirlemek için `index` kullanın.
21. `Coding For All` içinde `F` harfinin ilk geçtiği konumu belirlemek için `index` kullanın.
22. `Coding For All People` içinde `l` harfinin son geçtiği konumu belirlemek için `rfind` kullanın.
23. Aşağıdaki cümlede `'because'` kelimesinin ilk geçtiği konumu bulmak için `index` veya `find` kullanın: `'You cannot end a sentence with because because because is a conjunction'`
24. Aşağıdaki cümlede `'because'` kelimesinin son geçtiği konumu bulmak için `rindex` kullanın: `'You cannot end a sentence with because because because is a conjunction'`
25. Aşağıdaki cümlede `'because because because'` ifadesini dilimleyerek çıkarın: `'You cannot end a sentence with because because because is a conjunction'`
26. Aşağıdaki cümlede `'because'` kelimesinin ilk geçtiği konumu bulun: `'You cannot end a sentence with because because because is a conjunction'`
27. Aşağıdaki cümlede `'because because because'` ifadesini dilimleyerek çıkarın: `'You cannot end a sentence with because because because is a conjunction'`
28. `'Coding For All'` karakter dizisi `Coding` alt dizisi ile mi başlıyor?
29. `'Coding For All'` karakter dizisi `coding` alt dizisi ile mi bitiyor?
30. `'&nbsp;&nbsp; Coding For All &nbsp;&nbsp;&nbsp; &nbsp;'` &nbsp; verilen karakter dizisindeki baştaki ve sondaki boşlukları kaldırın.
31. Aşağıdaki değişkenlerden hangisi `isidentifier()` metodunu kullandığımızda `True` döndürür?
    - `30DaysOfPython`
    - `thirty_days_of_python`
32. Aşağıdaki liste bazı Python kütüphanelerinin adlarını içermektedir: `['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']`. Bu listeyi diyez ve boşluk karakter dizisi (`'# '`) ile birleştirin.
33. Aşağıdaki cümleleri ayırmak için yeni satır (`\n`) kaçış dizisini kullanın.
    ```py
    I am enjoying this challenge.
    I just wonder what is next.
    ```
34. Aşağıdaki satırları yazmak için sekme (`\t`) kaçış dizisini kullanın.
    ```py
    Name      Age     Country   City
    Asabeneh  250     Finland   Helsinki
    ```
35. Aşağıdakini görüntülemek için karakter dizisi biçimlendirme yöntemini kullanın:

```sh
radius = 10
area = 3.14 * radius ** 2
The area of a circle with radius 10 is 314 meters square.
```

36. Karakter dizisi biçimlendirme yöntemlerini kullanarak aşağıdakini oluşturun:

```sh
8 + 6 = 14
8 - 6 = 2
8 * 6 = 48
8 / 6 = 1.33
8 % 6 = 2
8 // 6 = 1
8 ** 6 = 262144
```

🎉 TEBRİKLER! 🎉

[<< 3. Gün](../03_Day_Operators/03_operators.md) | [5. Gün >>](../05_Day_Lists/05_lists.md)
