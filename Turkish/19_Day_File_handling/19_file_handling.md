<div align="center">
  <h1> 30 Günde Python: 19. Gün - Dosya İşlemleri (File Handling)</h1>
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

[<< 18. Gün](../18_Day_Regular_expressions/18_regular_expressions.md) | [20. Gün >>](../20_Day_Python_package_manager/20_python_package_manager.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 19. Gün](#-19-gün)
  - [Dosya İşlemleri (File Handling)](#dosya-i̇şlemleri-file-handling)
    - [Okumak İçin Dosya Açma](#okumak-i̇çin-dosya-açma)
    - [Yazmak ve Güncellemek İçin Dosya Açma](#yazmak-ve-güncellemek-i̇çin-dosya-açma)
    - [Dosya Silme](#dosya-silme)
  - [Dosya Türleri](#dosya-türleri)
    - [txt Uzantılı Dosyalar](#txt-uzantılı-dosyalar)
    - [json Uzantılı Dosyalar](#json-uzantılı-dosyalar)
    - [JSON Verisini Sözlüğe Dönüştürme](#json-verisini-sözlüğe-dönüştürme)
    - [Sözlüğü JSON Verisine Dönüştürme](#sözlüğü-json-verisine-dönüştürme)
    - [JSON Dosyası Olarak Kaydetme](#json-dosyası-olarak-kaydetme)
    - [csv Uzantılı Dosyalar](#csv-uzantılı-dosyalar)
    - [xlsx Uzantılı Dosyalar](#xlsx-uzantılı-dosyalar)
    - [xml Uzantılı Dosyalar](#xml-uzantılı-dosyalar)
  - [💻 Alıştırmalar: 19. Gün](#-alıştırmalar-19-gün)
    - [Alıştırmalar: Seviye 1](#alıştırmalar-seviye-1)
    - [Alıştırmalar: Seviye 2](#alıştırmalar-seviye-2)

# 📘 19. Gün

## Dosya İşlemleri (File Handling)

Şimdiye kadar farklı Python veri tiplerini gördük. Verilerimizi genellikle farklı dosya biçimlerinde saklarız. Bu bölümde dosya işlemlerine ek olarak farklı dosya biçimlerini (.txt, .json, .xml, .csv, .tsv, .excel) de inceleyeceğiz. İlk olarak en yaygın dosya biçimlerinden biri olan `.txt` dosyalarıyla çalışmaya aşina olalım.

Dosya işlemleri; dosya oluşturmamıza, okumamıza, güncellememize ve silmemize olanak tanıyan programlamanın önemli bir parçasıdır. Python'da dosyalarla çalışmak için yerleşik _open()_ fonksiyonunu kullanırız.

```py
# Söz dizimi
open('filename', mode) # kip (r, a, w, x, t, b); okuma, yazma veya güncelleme için kullanılabilir
```

- `"r"` - Read (Okuma) - Varsayılan değerdir. Bir dosyayı okumak için açar; dosya mevcut değilse hata döndürür.
- `"a"` - Append (Ekleme) - Bir dosyayı sonuna veri eklemek için açar; dosya mevcut değilse oluşturur.
- `"w"` - Write (Yazma) - Bir dosyayı yazmak için açar; dosya mevcut değilse oluşturur.
- `"x"` - Create (Oluşturma) - Belirtilen dosyayı oluşturur; dosya zaten mevcutsa hata döndürür.
- `"t"` - Text (Metin) - Varsayılan değerdir. Metin kipi.
- `"b"` - Binary (İkili) - İkili kip (örneğin görseller).

### Okumak İçin Dosya Açma

_open_ fonksiyonunun varsayılan kipi okumadır; bu nedenle `'r'` veya `'rt'` belirtmemize gerek yoktur. `files` dizininde `reading_file_example.txt` adında bir dosya oluşturup kaydettim. Nasıl yapıldığını görelim:

```py
f = open('./files/reading_file_example.txt')
print(f) # <_io.TextIOWrapper name='./files/reading_file_example.txt' mode='r' encoding='UTF-8'>
```

Yukarıdaki örnekte görebileceğiniz gibi açılan dosyayı yazdırdığımda dosya hakkında bazı bilgiler verdi. Açılan bir dosyanın farklı okuma metotları vardır: _read()_, _readline_, _readlines_. Açılan bir dosya _close()_ metodu ile kapatılmalıdır.

- _read()_: Metnin tamamını karakter dizisi (`str`) olarak okur. Okumak istediğimiz karakter sayısını sınırlandırmak istersek *read(number)* metoduna bir tam sayı (`int`) değeri verebiliriz.

```py
f = open('./files/reading_file_example.txt')
txt = f.read()
print(type(txt))
print(txt)
f.close()
```

```sh
# çıktı
<class 'str'>
This is an example to show how to open a file and read.
This is the second line of the text.
```

Metnin tamamını yazdırmak yerine metin dosyasının ilk 10 karakterini yazdıralım.

```py
f = open('./files/reading_file_example.txt')
txt = f.read(10)
print(type(txt))
print(txt)
f.close()
```

```sh
# çıktı
<class 'str'>
This is an
```

- _readline()_: Yalnızca ilk satırı okur.

```py
f = open('./files/reading_file_example.txt')
line = f.readline()
print(type(line))
print(line)
f.close()
```

```sh
# çıktı
<class 'str'>
This is an example to show how to open a file and read.
```

- _readlines()_: Tüm metni satır satır okur ve satırlardan oluşan bir liste döndürür.

```py
f = open('./files/reading_file_example.txt')
lines = f.readlines()
print(type(lines))
print(lines)
f.close()
```

```sh
# çıktı
<class 'list'>
['This is an example to show how to open a file and read.\n', 'This is the second line of the text.']
```

Tüm satırları bir liste olarak almanın bir diğer yolu _splitlines()_ kullanmaktır:

```py
f = open('./files/reading_file_example.txt')
lines = f.read().splitlines()
print(type(lines))
print(lines)
f.close()
```

```sh
# çıktı
<class 'list'>
['This is an example to show how to open a file and read.', 'This is the second line of the text.']
```

Bir dosyayı açtıktan sonra kapatmamız gerekir. Ancak dosyaları kapatmayı unutma ihtimali oldukça yüksektir. Dosyaları kendiliğinden kapatan _with_ ifadesini kullanarak dosya açmanın daha yeni bir yolu vardır. Önceki örneği _with_ yöntemiyle yeniden yazalım:

```py
with open('./files/reading_file_example.txt') as f:
    lines = f.read().splitlines()
    print(type(lines))
    print(lines)
```

```sh
# çıktı
<class 'list'>
['This is an example to show how to open a file and read.', 'This is the second line of the text.']
```

### Yazmak ve Güncellemek İçin Dosya Açma

Mevcut bir dosyaya yazmak için _open()_ fonksiyonuna parametre olarak bir kip eklememiz gerekir:

- `"a"` - append (ekleme) - Dosyanın sonuna ekleme yapar; dosya mevcut değilse yeni bir dosya oluşturur.
- `"w"` - write (yazma) - Mevcut içeriğin üzerine yazar; dosya mevcut değilse oluşturur.

Okuduğumuz dosyaya biraz metin ekleyelim:

```py
with open('./files/reading_file_example.txt','a') as f:
    f.write('This text has to be appended at the end')
```

Aşağıdaki yöntem, dosya mevcut değilse yeni bir dosya oluşturur:

```py
with open('./files/writing_file_example.txt','w') as f:
    f.write('This text will be written in a newly created file')
```

### Dosya Silme

Önceki bölümlerde _os_ modülünü kullanarak nasıl dizin oluşturulacağını ve silineceğini görmüştük. Şimdi de bir dosyayı silmek istediğimizde yine _os_ modülünü kullanırız.

```py
import os
os.remove('./files/example.txt')

```

Dosya mevcut değilse `remove` metodu bir hata fırlatacaktır; bu nedenle aşağıdaki gibi bir koşul kullanmak iyi bir yaklaşımdır:

```py
import os
if os.path.exists('./files/example.txt'):
    os.remove('./files/example.txt')
else:
    print('The file does not exist')
```

## Dosya Türleri

### txt Uzantılı Dosyalar

_txt_ uzantılı dosyalar çok yaygın bir veri biçimidir ve bunları bir önceki bölümde ele aldık. Şimdi JSON dosyalarına geçelim.

### json Uzantılı Dosyalar

JSON, *JavaScript Object Notation* (JavaScript Nesne Gösterimi) ifadesinin kısaltmasıdır. Aslında karakter dizisine dönüştürülmüş (stringified) bir JavaScript nesnesi veya Python sözlüğüdür.

_Örnek:_

```py
# sözlük
person_dct= {
    "name":"Asabeneh",
    "country":"Finland",
    "city":"Helsinki",
    "skills":["JavaScrip", "React","Python"]
}
# JSON: Sözlüğün karakter dizisi biçimi
person_json = "{'name': 'Asabeneh', 'country': 'Finland', 'city': 'Helsinki', 'skills': ['JavaScrip', 'React', 'Python']}"

# daha okunabilir hale getirmek için üç tırnak kullanarak çok satırlı yazıyoruz
person_json = '''{
    "name":"Asabeneh",
    "country":"Finland",
    "city":"Helsinki",
    "skills":["JavaScrip", "React","Python"]
}'''
```

### JSON Verisini Sözlüğe Dönüştürme

Bir JSON verisini sözlüğe dönüştürmek için önce `json` modülünü içe aktarır, ardından _loads_ metodunu kullanırız.

```py
import json
# JSON
person_json = '''{
    "name": "Asabeneh",
    "country": "Finland",
    "city": "Helsinki",
    "skills": ["JavaScrip", "React", "Python"]
}'''
# JSON verisini sözlüğe dönüştürelim
person_dct = json.loads(person_json)
print(type(person_dct))
print(person_dct)
print(person_dct['name'])
```

```sh
# çıktı
<class 'dict'>
{'name': 'Asabeneh', 'country': 'Finland', 'city': 'Helsinki', 'skills': ['JavaScrip', 'React', 'Python']}
Asabeneh
```

### Sözlüğü JSON Verisine Dönüştürme

Bir sözlüğü JSON verisine dönüştürmek için `json` modülündeki _dumps_ metodunu kullanırız.

```py
import json
# python sözlüğü
person = {
    "name": "Asabeneh",
    "country": "Finland",
    "city": "Helsinki",
    "skills": ["JavaScrip", "React", "Python"]
}
# json biçimine dönüştürelim
person_json = json.dumps(person, indent=4) # indent 2, 4, 8 olabilir; json çıktısını güzelleştirir
print(type(person_json))
print(person_json)
```

```sh
# çıktı
# yazdırdığınızda dış tırnak işaretleri görünmez ama aslında bir karakter dizisidir
# JSON'un ayrı bir veri tipi yoktur, karakter dizisi (string) tipindedir.
<class 'str'>
{
    "name": "Asabeneh",
    "country": "Finland",
    "city": "Helsinki",
    "skills": [
        "JavaScrip",
        "React",
        "Python"
    ]
}
```

### JSON Dosyası Olarak Kaydetme

Verilerimizi bir JSON dosyası olarak da kaydedebiliriz. Aşağıdaki adımları kullanarak bir JSON dosyası olarak kaydedelim. Bir JSON dosyası yazmak için `json.dump()` metodunu kullanırız; bu metot sözlük, çıktı dosyası, `ensure_ascii` ve `indent` parametrelerini alabilir.

```py
import json
# python sözlüğü
person = {
    "name": "Asabeneh",
    "country": "Finland",
    "city": "Helsinki",
    "skills": ["JavaScrip", "React", "Python"]
}
with open('./files/json_example.json', 'w', encoding='utf-8') as f:
    json.dump(person, f, ensure_ascii=False, indent=4)
```

Yukarıdaki kodda karakter kodlaması (`encoding`) ve girintileme (`indent`) kullanıyoruz. Girintileme, JSON dosyasının kolay okunmasını sağlar.

### csv Uzantılı Dosyalar

CSV, *comma separated values* (virgülle ayrılmış değerler) ifadesinin kısaltmasıdır. CSV, hesap tablosu veya veritabanı gibi tablo halindeki verileri saklamak için kullanılan basit bir dosya biçimidir. CSV, veri biliminde çok yaygın kullanılan bir veri biçimidir.

**Örnek:**

```csv
"name","country","city","skills"
"Asabeneh","Finland","Helsinki","JavaScript"
```

**Örnek:**

```py
import csv
with open('./files/csv_example.csv') as f:
    csv_reader = csv.reader(f, delimiter=',') # csv okumak için reader metodunu kullanıyoruz
    line_count = 0
    for row in csv_reader:
        if line_count == 0:
            print(f'Column names are :{", ".join(row)}')
            line_count += 1
        else:
            print(
                f'\t{row[0]} is a teachers. He lives in {row[1]}, {row[2]}.')
            line_count += 1
    print(f'Number of lines:  {line_count}')
```

```sh
# çıktı:
Column names are :name, country, city, skills
Number of lines:  1
        Asabeneh is a teacher. He lives in Finland, Helsinki.
Number of lines:  2
```

### xlsx Uzantılı Dosyalar

Excel dosyalarını okumak için _xlrd_ paketini kurmamız gerekir. Bu konuyu `pip` kullanarak paket kurulumunu işledikten sonra ele alacağız.

```py
import xlrd
excel_book = xlrd.open_workbook('sample.xls')
print(excel_book.nsheets)
print(excel_book.sheet_names)
```

### xml Uzantılı Dosyalar

XML, HTML'e benzeyen bir başka yapılandırılmış veri biçimidir. XML'de etiketler önceden tanımlanmış değildir. İlk satır bir XML bildirimidir. `person` etiketi XML'in kök (root) etiketidir. `person` etiketinin bir `gender` (cinsiyet) niteliği vardır.
**Örnek: XML**

```xml
<?xml version="1.0"?>
<person gender="female">
  <name>Asabeneh</name>
  <country>Finland</country>
  <city>Helsinki</city>
  <skills>
    <skill>JavaScrip</skill>
    <skill>React</skill>
    <skill>Python</skill>
  </skills>
</person>
```

Bir XML dosyasının nasıl okunacağı hakkında daha fazla bilgi için [dokümantasyona](https://docs.python.org/2/library/xml.etree.elementtree.html) göz atabilirsiniz.

```py
import xml.etree.ElementTree as ET
tree = ET.parse('./files/xml_example.xml')
root = tree.getroot()
print('Root tag:', root.tag)
print('Attribute:', root.attrib)
for child in root:
    print('field: ', child.tag)
```

```sh
# çıktı
Root tag: person
Attribute: {'gender': 'male'}
field: name
field: country
field: city
field: skills
```

🌕 Büyük bir ilerleme kaydediyorsunuz. İvmenizi koruyun ve harika çalışmaya devam edin. Şimdi zihninizi ve becerilerinizi geliştirmek için biraz alıştırma yapın.

## 💻 Alıştırmalar: 19. Gün

### Alıştırmalar: Seviye 1

1. Bir metindeki satır sayısını ve kelime sayısını hesaplayan bir fonksiyon yazın. Tüm dosyalar `data` klasöründedir:
   1) `obama_speech.txt` dosyasını okuyun ve satır ile kelime sayısını hesaplayın
   2) `michelle_obama_speech.txt` dosyasını okuyun ve satır ile kelime sayısını hesaplayın
   3) `donald_speech.txt` dosyasını okuyun ve satır ile kelime sayısını hesaplayın
   4) `melina_trump_speech.txt` dosyasını okuyun ve satır ile kelime sayısını hesaplayın
2. `data` dizinindeki `countries_data.json` veri dosyasını okuyun ve en çok konuşulan on dili bulan bir fonksiyon oluşturun

   ```py
   # Çıktınız şu şekilde görünmelidir
   print(most_spoken_languages(filename='./data/countries_data.json', 10))
   [(91, 'English'),
   (45, 'French'),
   (25, 'Arabic'),
   (24, 'Spanish'),
   (9, 'Russian'),
   (9, 'Portuguese'),
   (8, 'Dutch'),
   (7, 'German'),
   (5, 'Chinese'),
   (4, 'Swahili'),
   (4, 'Serbian')]

   # Çıktınız şu şekilde görünmelidir
   print(most_spoken_languages(filename='./data/countries_data.json', 3))
   [(91, 'English'),
   (45, 'French'),
   (25, 'Arabic')]
   ```

3. `data` dizinindeki `countries_data.json` veri dosyasını okuyun ve en kalabalık on ülkenin listesini oluşturan bir fonksiyon yazın

   ```py
   # Çıktınız şu şekilde görünmelidir
   print(most_populated_countries(filename='./data/countries_data.json', 10))

   [
   {'country': 'China', 'population': 1377422166},
   {'country': 'India', 'population': 1295210000},
   {'country': 'United States of America', 'population': 323947000},
   {'country': 'Indonesia', 'population': 258705000},
   {'country': 'Brazil', 'population': 206135893},
   {'country': 'Pakistan', 'population': 194125062},
   {'country': 'Nigeria', 'population': 186988000},
   {'country': 'Bangladesh', 'population': 161006790},
   {'country': 'Russian Federation', 'population': 146599183},
   {'country': 'Japan', 'population': 126960000}
   ]

   # Çıktınız şu şekilde görünmelidir

   print(most_populated_countries(filename='./data/countries_data.json', 3))
   [
   {'country': 'China', 'population': 1377422166},
   {'country': 'India', 'population': 1295210000},
   {'country': 'United States of America', 'population': 323947000}
   ]
   ```

### Alıştırmalar: Seviye 2

1. `email_exchange_big.txt` dosyasından gelen tüm e-posta adreslerini bir liste olarak çıkarın.
2. İngilizcedeki en yaygın kelimeleri bulun. Fonksiyonunuzun adını `find_most_common_words` koyun; bu fonksiyon bir karakter dizisi veya dosya ile kelime sayısını belirten pozitif bir tam sayı olmak üzere iki parametre almalıdır. Fonksiyonunuz azalan sırada demetlerden (`tuple`) oluşan bir liste döndürmelidir. Çıktıyı kontrol edin:

```py
    # Çıktınız şu şekilde görünmelidir
    print(find_most_common_words('sample.txt', 10))
    [(10, 'the'),
    (8, 'be'),
    (6, 'to'),
    (6, 'of'),
    (5, 'and'),
    (4, 'a'),
    (4, 'in'),
    (3, 'that'),
    (2, 'have'),
    (2, 'I')]

    # Çıktınız şu şekilde görünmelidir
    print(find_most_common_words('sample.txt', 5))

    [(10, 'the'),
    (8, 'be'),
    (6, 'to'),
    (6, 'of'),
    (5, 'and')]
```

3. `find_most_frequent_words` fonksiyonunu kullanarak şunları bulun:
   1) [Obama'nın konuşmasında](https://github.com/Asabeneh/30-Days-Of-Python/blob/master/data/obama_speech.txt) en sık kullanılan on kelime
   2) [Michelle'in konuşmasında](https://github.com/Asabeneh/30-Days-Of-Python/blob/master/data/michelle_obama_speech.txt) en sık kullanılan on kelime
   3) [Trump'ın konuşmasında](https://github.com/Asabeneh/30-Days-Of-Python/blob/master/data/donald_speech.txt) en sık kullanılan on kelime
   4) [Melina'nın konuşmasında](https://github.com/Asabeneh/30-Days-Of-Python/blob/master/data/melina_trump_speech.txt) en sık kullanılan on kelime
4. İki metin arasındaki benzerliği kontrol eden bir Python uygulaması yazın. Parametre olarak bir dosya veya karakter dizisi alır ve iki metnin benzerliğini değerlendirir. Örneğin [Michelle'in](https://github.com/Asabeneh/30-Days-Of-Python/blob/master/data/michelle_obama_speech.txt) ve [Melina'nın](https://github.com/Asabeneh/30-Days-Of-Python/blob/master/data/melina_trump_speech.txt) konuşma metinleri arasındaki benzerliği kontrol edin. Birkaç fonksiyona ihtiyacınız olabilir: metni temizlemek için bir fonksiyon (`clean_text`), yardımcı/etkisiz kelimeleri kaldırmak için bir fonksiyon (`remove_support_words`) ve son olarak benzerliği kontrol etmek için bir fonksiyon (`check_text_similarity`). [Etkisiz kelimelerin (stop words)](https://github.com/Asabeneh/30-Days-Of-Python/blob/master/data/stop_words.py) listesi `data` dizinindedir.
5. `romeo_and_juliet.txt` dosyasında en çok tekrar eden 10 kelimeyi bulun.
6. [Hacker News CSV](https://github.com/Asabeneh/30-Days-Of-Python/blob/master/data/hacker_news.csv) dosyasını okuyun ve şunları bulun:
   1) `python` veya `Python` içeren satır sayısını hesaplayın
   2) `JavaScript`, `javascript` veya `Javascript` içeren satır sayısını hesaplayın
   3) `Java` içeren ancak `JavaScript` içermeyen satır sayısını hesaplayın

🎉 TEBRİKLER! 🎉

[<< 18. Gün](../18_Day_Regular_expressions/18_regular_expressions.md) | [20. Gün >>](../20_Day_Python_package_manager/20_python_package_manager.md)
