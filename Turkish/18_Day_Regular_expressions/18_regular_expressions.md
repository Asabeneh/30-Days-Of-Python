<div align="center">
  <h1> 30 Günde Python: 18. Gün - Düzenli İfadeler (Regular Expressions)</h1>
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

[<< 17. Gün](../17_Day_Exception_handling/17_exception_handling.md) | [19. Gün >>](../19_Day_File_handling/19_file_handling.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 18. Gün](#-18-gün)
  - [Düzenli İfadeler (Regular Expressions)](#düzenli-i̇fadeler-regular-expressions)
    - [*re* Modülü](#re-modülü)
    - [*re* Modülündeki Metotlar](#re-modülündeki-metotlar)
      - [Match](#match)
      - [Search](#search)
      - [*findall* Kullanarak Tüm Eşleşmeleri Arama](#findall-kullanarak-tüm-eşleşmeleri-arama)
      - [Alt Karakter Dizisini Değiştirme](#alt-karakter-dizisini-değiştirme)
  - [RegEx Split Kullanarak Metni Bölme](#regex-split-kullanarak-metni-bölme)
  - [RegEx Desenleri Yazma](#regex-desenleri-yazma)
    - [Köşeli Parantez](#köşeli-parantez)
    - [RegEx'te Kaçış Karakteri(\\)](#regexte-kaçış-karakteri)
    - [Bir veya Daha Fazla Kez(+)](#bir-veya-daha-fazla-kez)
    - [Nokta(.)](#nokta)
    - [Sıfır veya Daha Fazla Kez(\*)](#sıfır-veya-daha-fazla-kez)
    - [Sıfır veya Bir Kez(?)](#sıfır-veya-bir-kez)
    - [RegEx'te Niceleyiciler (Quantifier)](#regexte-niceleyiciler-quantifier)
    - [Şapka ^](#şapka-)
  - [💻 Alıştırmalar: 18. Gün](#-alıştırmalar-18-gün)
    - [Alıştırmalar: Seviye 1](#alıştırmalar-seviye-1)
    - [Alıştırmalar: Seviye 2](#alıştırmalar-seviye-2)
    - [Alıştırmalar: Seviye 3](#alıştırmalar-seviye-3)

# 📘 18. Gün

## Düzenli İfadeler (Regular Expressions)

Düzenli ifade (*regular expression* veya kısaca *RegEx*), verilerdeki desenleri (kalıpları) bulmaya yardımcı olan özel bir metin dizisidir. Bir RegEx, farklı bir veri içinde belirli bir desenin var olup olmadığını kontrol etmek için kullanılabilir. Python'da RegEx kullanmak için öncelikle *re* adlı RegEx modülünü içe aktarmamız gerekir.

### *re* Modülü

Modülü içe aktardıktan sonra desenleri tespit etmek veya bulmak için kullanabiliriz.

```py
import re
```

### *re* Modülündeki Metotlar

Bir deseni bulmak için, karakter dizisi içinde eşleşme aramamıza olanak tanıyan farklı *re* metotlarını ve karakter kümelerini kullanırız.

- *re.match()*: Yalnızca karakter dizisinin ilk satırının başında arama yapar; eşleşme bulunursa eşleşme nesnesini (*Match object*), aksi halde `None` döndürür.
- *re.search*: Çok satırlı karakter dizileri de dahil olmak üzere karakter dizisinin herhangi bir yerinde eşleşme varsa bir eşleşme nesnesi döndürür.
- *re.findall*: Tüm eşleşmeleri içeren bir liste döndürür.
- *re.split*: Bir karakter dizisi alır, eşleşme noktalarından böler ve bir liste döndürür.
- *re.sub*: Bir karakter dizisi içindeki bir veya birden fazla eşleşmeyi değiştirir.

#### Match

```py
# söz dizimi
re.match(substring, string, re.I)
# substring bir karakter dizisi veya desendir, string içinde desen aradığımız metindir, re.I ise büyük/küçük harf duyarsızlığı (case ignore) bayrağıdır
```

```py
import re

txt = 'I love to teach python and javaScript'
# span ve match bilgilerini içeren bir nesne döndürür
match = re.match('I love to teach', txt, re.I)
print(match)  # <re.Match object; span=(0, 15), match='I love to teach'>
# span kullanarak eşleşmenin başlangıç ve bitiş konumunu demet (tuple) olarak alabiliriz
span = match.span()
print(span)     # (0, 15)
# span içerisinden başlangıç ve bitiş konumlarını bulalım
start, end = span
print(start, end)  # 0 15
substring = txt[start:end]
print(substring)       # I love to teach
```

Yukarıdaki örnekten görebileceğiniz üzere aradığımız desen (veya alt karakter dizisi) *I love to teach* ifadesidir. `match` fonksiyonu **yalnızca** metin bu desenle başlıyorsa bir nesne döndürür.

```py
import re

txt = 'I love to teach python and javaScript'
match = re.match('I like to teach', txt, re.I)
print(match)  # None
```

Karakter dizisi *I like to teach* ile başlamadığı için eşleşme bulunamamış ve `match` metodu `None` döndürmüştür.

#### Search

```py
# söz dizimi
re.search(substring, string, re.I)
# substring bir desendir, string içinde desen aradığımız metindir, re.I ise büyük/küçük harf duyarsızlığı bayrağıdır
```

```py
import re

txt = '''Python is the most beautiful language that a human being has ever created.
I recommend python for a first programming language'''

# span ve match bilgilerini içeren bir nesne döndürür
match = re.search('first', txt, re.I)
print(match)  # <re.Match object; span=(100, 105), match='first'>
# span kullanarak eşleşmenin başlangıç ve bitiş konumunu demet (tuple) olarak alabiliriz
span = match.span()
print(span)     # (100, 105)
# span içerisinden başlangıç ve bitiş konumlarını bulalım
start, end = span
print(start, end)  # 100 105
substring = txt[start:end]
print(substring)       # first
```

Gördüğünüz gibi `search`, deseni tüm metin boyunca arayabildiği için `match` metodundan çok daha kullanışlıdır. `search`, bulunan ilk eşleşmeyi içeren bir eşleşme nesnesi döndürür; aksi takdirde *None* döndürür. Çok daha iyi bir *re* fonksiyonu ise *findall* fonksiyonudur. Bu fonksiyon deseni tüm karakter dizisi boyunca kontrol eder ve bulunan tüm eşleşmeleri bir liste olarak döndürür.

#### *findall* Kullanarak Tüm Eşleşmeleri Arama

*findall()* tüm eşleşmeleri bir liste olarak döndürür.

```py
txt = '''Python is the most beautiful language that a human being has ever created.
I recommend python for a first programming language'''

# Bir liste döndürür
matches = re.findall('language', txt, re.I)
print(matches)  # ['language', 'language']
```

Gördüğünüz gibi *language* kelimesi karakter dizisinde iki kez bulundu. Biraz daha pratik yapalım.
Şimdi karakter dizisinde hem `Python` hem de `python` kelimelerini arayacağız:

```py
txt = '''Python is the most beautiful language that a human being has ever created.
I recommend python for a first programming language'''

# Bir liste döndürür
matches = re.findall('python', txt, re.I)
print(matches)  # ['Python', 'python']

```

*re.I* kullandığımız için hem küçük hem de büyük harfli eşleşmeler dahil edilir. Eğer `re.I` bayrağını kullanmazsak desenimizi farklı şekilde yazmamız gerekir. İnceleyelim:

```py
txt = '''Python is the most beautiful language that a human being has ever created.
I recommend python for a first programming language'''

matches = re.findall('Python|python', txt)
print(matches)  # ['Python', 'python']

#
matches = re.findall('[Pp]ython', txt)
print(matches)  # ['Python', 'python']

```

#### Alt Karakter Dizisini Değiştirme

```py
txt = '''Python is the most beautiful language that a human being has ever created.
I recommend python for a first programming language'''

match_replaced = re.sub('Python|python', 'JavaScript', txt, re.I)
print(match_replaced)  # JavaScript is the most beautiful language that a human being has ever created.I recommend JavaScript for a first programming language
# VEYA
match_replaced = re.sub('[Pp]ython', 'JavaScript', txt, re.I)
print(match_replaced)  # JavaScript is the most beautiful language that a human being has ever created.I recommend JavaScript for a first programming language
```

Bir örnek daha ekleyelim. Aşağıdaki karakter dizisini `%` sembolünü kaldırmadığımız sürece okumak gerçekten çok zordur. `%` sembolünü boş bir karakter dizisiyle değiştirmek metni temizleyecektir.

```py

txt = '''%I a%m te%%a%%che%r% a%n%d %% I l%o%ve te%ach%ing.
T%he%re i%s n%o%th%ing as r%ewarding a%s e%duc%at%i%ng a%n%d e%m%p%ow%er%ing p%e%o%ple.
I fo%und te%a%ching m%ore i%n%t%er%%es%ting t%h%an any other %jobs.
D%o%es thi%s m%ot%iv%a%te %y%o%u to b%e a t%e%a%cher?'''

matches = re.sub('%', '', txt)
print(matches)
```

```sh
I am teacher and I love teaching.
There is nothing as rewarding as educating and empowering people.
I found teaching more interesting than any other jobs. Does this motivate you to be a teacher?
```

## RegEx Split Kullanarak Metni Bölme

```py
txt = '''I am teacher and  I love teaching.
There is nothing as rewarding as educating and empowering people.
I found teaching more interesting than any other jobs.
Does this motivate you to be a teacher?'''
print(re.split('\n', txt)) # satır sonu sembolü olan \n kullanarak bölme
```

```sh
['I am teacher and  I love teaching.', 'There is nothing as rewarding as educating and empowering people.', 'I found teaching more interesting than any other jobs.', 'Does this motivate you to be a teacher?']
```

## RegEx Desenleri Yazma

Bir karakter dizisi değişkeni tanımlamak için tek veya çift tırnak kullanırız. Bir RegEx değişkeni tanımlamak için ise `r''` (ham karakter dizisi / *raw string*) kullanırız.
Aşağıdaki desen yalnızca küçük harfle yazılmış `apple` kelimesini tanır; bunu büyük/küçük harfe duyarsız hale getirmek için ya desenimizi yeniden yazmalı ya da bir bayrak (*flag*) eklemeliyiz.

```py
import re

regex_pattern = r'apple'
txt = 'Apple and banana are fruits. An old cliche says an apple a day a doctor way has been replaced by a banana a day keeps the doctor far far away. '
matches = re.findall(regex_pattern, txt)
print(matches)  # ['apple']

# Büyük/küçük harfe duyarsız yapmak için bayrak ekleme
matches = re.findall(regex_pattern, txt, re.I)
print(matches)  # ['Apple', 'apple']
# veya karakter kümesi yöntemini kullanabiliriz
regex_pattern = r'[Aa]pple'  # bu, ilk harfin A veya a olabileceği anlamına gelir (Apple veya apple)
matches = re.findall(regex_pattern, txt)
print(matches)  # ['Apple', 'apple']

```

- `[]`: Bir karakter kümesi
  - `[a-c]`: `a` veya `b` veya `c` anlamına gelir
  - `[a-z]`: `a`'dan `z`'ye herhangi bir küçük harf anlamına gelir
  - `[A-Z]`: `A`'dan `Z`'ye herhangi bir büyük harf anlamına gelir
  - `[0-3]`: `0` veya `1` veya `2` veya `3` anlamına gelir
  - `[0-9]`: `0`'dan `9`'a herhangi bir rakam anlamına gelir
  - `[A-Za-z0-9]`: `a`'dan `z`'ye, `A`'dan `Z`'ye veya `0`'dan `9`'a herhangi bir tek karakter
- `\`: Özel karakterlerden kaçış (*escape*) için kullanılır
  - `\d`: Karakter dizisinin rakam (`0-9` arası sayılar) içerdiği yerlerle eşleşir
  - `\D`: Karakter dizisinin rakam içermediği yerlerle eşleşir
- `.`: Yeni satır karakteri (`\n`) dışındaki herhangi bir karakter
- `^`: İle başlar
  - `r'^substring'`, örneğin `r'^love'`: `love` kelimesiyle başlayan bir cümle
  - `r'[^abc]'`: `a` olmayan, `b` olmayan, `c` olmayan karakterler anlamına gelir
- `$`: İle biter
  - `r'substring$'`, örneğin `r'love$'`: `love` kelimesiyle biten bir cümle
- `*`: Sıfır veya daha fazla kez
  - `r'[a]*'`: `a` karakterinin isteğe bağlı olduğu veya birden çok kez geçebileceği anlamına gelir
- `+`: Bir veya daha fazla kez
  - `r'[a]+'`: En az bir kez (veya daha fazla) anlamına gelir
- `?`: Sıfır veya bir kez
  - `r'[a]?'`: Sıfır kez veya bir kez anlamına gelir
- `{3}`: Tam olarak 3 karakter
- `{3,}`: En az 3 karakter
- `{3,8}`: 3 ile 8 arası karakter
- `|`: Ya o ya bu (*veya*)
  - `r'apple|banana'`: `apple` veya `banana` anlamına gelir
- `()`: Yakalama ve gruplama (*capture and group*)

![Düzenli İfadeler Kopya Kağıdı](../../images/regex.png)

Yukarıdaki meta karakterleri netleştirmek için örnekler kullanalım.

### Köşeli Parantez

Küçük ve büyük harfleri dahil etmek için köşeli parantez kullanalım:

```py
regex_pattern = r'[Aa]pple' # bu köşeli parantez A veya a anlamına gelir
txt = 'Apple and banana are fruits. An old cliche says an apple a day a doctor way has been replaced by a banana a day keeps the doctor far far away.'
matches = re.findall(regex_pattern, txt)
print(matches)  # ['Apple', 'apple']
```

`banana` kelimesini de aramak istersek deseni aşağıdaki gibi yazarız:

```py
regex_pattern = r'[Aa]pple|[Bb]anana' # köşeli parantezler A veya a ya da B veya b anlamına gelir
txt = 'Apple and banana are fruits. An old cliche says an apple a day a doctor way has been replaced by a banana a day keeps the doctor far far away.'
matches = re.findall(regex_pattern, txt)
print(matches)  # ['Apple', 'banana', 'apple', 'banana']
```

Köşeli parantez ve *veya* (`|`) operatörünü kullanarak `Apple`, `apple`, `Banana` ve `banana` kelimelerini ayıklamayı başardık.

### RegEx'te Kaçış Karakteri(\\)

```py
regex_pattern = r'\d'  # d, rakamlar anlamına gelen özel bir karakterdir
txt = 'This regular expression example was made on December 6,  2019 and revised on July 8, 2021'
matches = re.findall(regex_pattern, txt)
print(matches)  # ['6', '2', '0', '1', '9', '8', '2', '0', '2', '1'], istediğimiz şey bu değil
```

### Bir veya Daha Fazla Kez(+)

```py
regex_pattern = r'\d+'  # d rakamlar anlamına gelen özel bir karakterdir, + ise bir veya daha fazla kez demektir
txt = 'This regular expression example was made on December 6,  2019 and revised on July 8, 2021'
matches = re.findall(regex_pattern, txt)
print(matches)  # ['6', '2019', '8', '2021'] - işte şimdi çok daha iyi!
```

### Nokta(.)

```py
regex_pattern = r'[a].'  # buradaki köşeli parantez a anlamına, . ise yeni satır dışındaki herhangi bir karakter anlamına gelir
txt = '''Apple and banana are fruits'''
matches = re.findall(regex_pattern, txt)
print(matches)  # ['an', 'an', 'an', 'a ', 'ar']

regex_pattern = r'[a].+'  # . herhangi bir karakter, + herhangi bir karakterden bir veya daha fazla kez
matches = re.findall(regex_pattern, txt)
print(matches)  # ['and banana are fruits']
```

### Sıfır veya Daha Fazla Kez(\*)

Sıfır veya birden çok kez. Desen hiç geçmeyebilir veya birden çok kez geçebilir.

```py
regex_pattern = r'[a].*'  # . herhangi bir karakter, * herhangi bir karakterden sıfır veya daha fazla kez
txt = '''Apple and banana are fruits'''
matches = re.findall(regex_pattern, txt)
print(matches)  # ['and banana are fruits']
```

### Sıfır veya Bir Kez(?)

Sıfır veya bir kez. Desen hiç geçmeyebilir veya bir kez geçebilir.

```py
txt = '''I am not sure if there is a convention how to write the word e-mail.
Some people write it as email others may write it as Email or E-mail.'''
regex_pattern = r'[Ee]-?mail'  # buradaki ? işareti '-' karakterinin isteğe bağlı olduğu anlamına gelir
matches = re.findall(regex_pattern, txt)
print(matches)  # ['e-mail', 'email', 'Email', 'E-mail']
```

### RegEx'te Niceleyiciler (Quantifier)

Bir metinde aradığımız alt karakter dizisinin uzunluğunu süslü parantez kullanarak belirtebiliriz. Uzunluğu 4 karakter olan bir alt karakter dizisiyle ilgilendiğimizi düşünelim:

```py
txt = 'This regular expression example was made on December 6,  2019 and revised on July 8, 2021'
regex_pattern = r'\d{4}'  # tam olarak dört kez
matches = re.findall(regex_pattern, txt)
print(matches)  # ['2019', '2021']

txt = 'This regular expression example was made on December 6,  2019 and revised on July 8, 2021'
regex_pattern = r'\d{1,4}'  # 1 ile 4 arası rakam
matches = re.findall(regex_pattern, txt)
print(matches)  # ['6', '2019', '8', '2021'] 
```

### Şapka ^

- İle başlar (*Starts with*)

```py
txt = 'This regular expression example was made on December 6,  2019 and revised on July 8, 2021'
regex_pattern = r'^This'  # ^ ile başlar anlamına gelir
matches = re.findall(regex_pattern, txt)
print(matches)  # ['This']
```

- Olumsuzlama (*Negation*)

```py
txt = 'This regular expression example was made on December 6,  2019 and revised on July 8, 2021'
regex_pattern = r'[^A-Za-z ]+'  # karakter kümesi içindeki ^ olumsuzlama anlamına gelir: A-Z değil, a-z değil, boşluk değil
matches = re.findall(regex_pattern, txt)
print(matches)  # ['6,', '2019', '8,', '2021']
```

## 💻 Alıştırmalar: 18. Gün

### Alıştırmalar: Seviye 1

1. Aşağıdaki paragrafta en sık geçen kelime hangisidir?

```py
    paragraph = 'I love teaching. If you do not love teaching what else can you love. I love Python if you do not love something which can give you all the capabilities to develop an application what else can you love.'
```

```sh
    [
    (6, 'love'),
    (5, 'you'),
    (3, 'can'),
    (2, 'what'),
    (2, 'teaching'),
    (2, 'not'),
    (2, 'else'),
    (2, 'do'),
    (2, 'I'),
    (1, 'which'),
    (1, 'to'),
    (1, 'the'),
    (1, 'something'),
    (1, 'if'),
    (1, 'give'),
    (1, 'develop'),
    (1, 'capabilities'),
    (1, 'application'),
    (1, 'an'),
    (1, 'all'),
    (1, 'Python'),
    (1, 'If')
    ]
```

2. Yatay `x` ekseni üzerindeki bazı parçacıkların konumları negatif yönde `-12`, `-4`, `-3` ve `-1`, başlangıç noktasında (orijinde) `0`, pozitif yönde ise `4` ve `8` olarak verilmiştir. Bu metnin tamamından söz konusu sayıları ayıklayın ve birbirine en uzak iki parçacık arasındaki mesafeyi bulun.

```py
points = ['-12', '-4', '-3', '-1', '0', '4', '8']
sorted_points =  [-12, -4, -3, -1, -1, 0, 2, 4, 8]
distance = 8 -(-12) # 20
```

### Alıştırmalar: Seviye 2

1. Bir karakter dizisinin geçerli bir Python değişken adı olup olmadığını belirleyen bir düzenli ifade deseni yazın.

    ```py
    is_valid_variable('first_name') # True
    is_valid_variable('first-name') # False
    is_valid_variable('1first_name') # False
    is_valid_variable('firstname') # True
    ```

### Alıştırmalar: Seviye 3

1. Aşağıdaki metni temizleyin. Temizledikten sonra karakter dizisinde en sık geçen üç kelimeyi sayın.

    ```py
    sentence = '''%I $am@% a %tea@cher%, &and& I lo%#ve %tea@ching%;. There $is nothing; &as& mo@re rewarding as educa@ting &and& @emp%o@wering peo@ple. ;I found tea@ching m%o@re interesting tha@n any other %jo@bs. %Do@es thi%s mo@tivate yo@u to be a tea@cher!?'''

    print(clean_text(sentence));
    I am a teacher and I love teaching There is nothing as more rewarding as educating and empowering people I found teaching more interesting than any other jobs Does this motivate you to be a teacher
    print(most_frequent_words(cleaned_text)) # [(3, 'I'), (2, 'teaching'), (2, 'teacher')]
    ```

🎉 TEBRİKLER! 🎉

[<< 17. Gün](../17_Day_Exception_handling/17_exception_handling.md) | [19. Gün >>](../19_Day_File_handling/19_file_handling.md)
