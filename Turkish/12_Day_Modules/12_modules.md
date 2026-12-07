<div align="center">
  <h1> 30 Günde Python: 12. Gün - Modüller (Modules)</h1>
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

[<< 11. Gün](../11_Day_Functions/11_functions.md) | [13. Gün >>](../13_Day_List_comprehension/13_list_comprehension.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 12. Gün](#-12-gün)
  - [Modüller (Modules)](#modüller-modules)
    - [Modül Nedir](#modül-nedir)
    - [Modül Oluşturma](#modül-oluşturma)
    - [Modülü İçe Aktarma](#modülü-i̇çe-aktarma)
    - [Bir Modülden Fonksiyonları İçe Aktarma](#bir-modülden-fonksiyonları-i̇çe-aktarma)
    - [Bir Modülden Fonksiyonları İçe Aktarma ve Yeniden Adlandırma](#bir-modülden-fonksiyonları-i̇çe-aktarma-ve-yeniden-adlandırma)
  - [Yerleşik Modülleri İçe Aktarma](#yerleşik-modülleri-i̇çe-aktarma)
    - [OS Modülü](#os-modülü)
    - [Sys Modülü](#sys-modülü)
    - [Statistics Modülü](#statistics-modülü)
    - [Math Modülü](#math-modülü)
    - [String Modülü](#string-modülü)
    - [Random Modülü](#random-modülü)
  - [💻 Alıştırmalar: 12. Gün](#-alıştırmalar-12-gün)
    - [Alıştırmalar: Seviye 1](#alıştırmalar-seviye-1)
    - [Alıştırmalar: Seviye 2](#alıştırmalar-seviye-2)
    - [Alıştırmalar: Seviye 3](#alıştırmalar-seviye-3)

# 📘 12. Gün

## Modüller (Modules)

### Modül Nedir

Modül, bir uygulamaya dahil edilebilecek bir dizi kod veya bir dizi fonksiyon içeren bir dosyadır. Bir modül tek bir değişken, bir fonksiyon veya büyük bir kod tabanı içeren bir dosya olabilir.

### Modül Oluşturma

Bir modül oluşturmak için kodlarımızı bir Python betiğine yazarız ve bunu `.py` uzantılı bir dosya olarak kaydederiz. Proje klasörünüzün içinde `mymodule.py` adında bir dosya oluşturun. Şimdi bu dosyaya biraz kod yazalım.

```py
# mymodule.py dosyası
def generate_full_name(firstname, lastname):
    return firstname + ' ' + lastname
```

Proje dizininizde `main.py` dosyasını oluşturun ve `mymodule.py` dosyasını içe aktarın.

### Modülü İçe Aktarma

Dosyayı içe aktarmak için _import_ anahtar kelimesini ve yalnızca dosyanın adını (uzantısız olarak) kullanırız.

```py
# main.py dosyası
import mymodule
print(mymodule.generate_full_name('Asabeneh', 'Yetayeh')) # Asabeneh Yetayeh
```

### Bir Modülden Fonksiyonları İçe Aktarma

Bir dosyada birden fazla fonksiyon bulundurabilir ve tüm bu fonksiyonları ayrı ayrı içe aktarabiliriz.

```py
# main.py dosyası
from mymodule import generate_full_name, sum_two_nums, person, gravity
print(generate_full_name('Asabneh','Yetayeh'))
print(sum_two_nums(1,9))
mass = 100
weight = mass * gravity
print(weight)
print(person['firstname'])
```

### Bir Modülden Fonksiyonları İçe Aktarma ve Yeniden Adlandırma

İçe aktarma sırasında modülün veya içe aktarılan öğelerin adını yeniden adlandırabiliriz.

```py
# main.py dosyası
from mymodule import generate_full_name as fullname, sum_two_nums as total, person as p, gravity as g
print(fullname('Asabneh','Yetayeh'))
print(total(1, 9))
mass = 100 
weight = mass * g
print(weight)
print(p)
print(p['firstname'])
```

## Yerleşik Modülleri İçe Aktarma

Diğer programlama dillerinde olduğu gibi, _import_ anahtar kelimesini kullanarak yerleşik dosya veya fonksiyonları da içe aktarabiliriz. Çoğu zaman kullanacağımız yaygın modülleri içe aktaralım. Yaygın yerleşik modüllerden bazıları şunlardır: _math_, _datetime_, _os_, _sys_, _random_, _statistics_, _collections_, _json_, _re_

### OS Modülü

Python _os_ modülünü kullanarak pek çok işletim sistemi görevini otomatik olarak gerçekleştirmek mümkündür. Python'daki OS modülü; bir dizin (klasör) oluşturma, mevcut çalışma dizinini değiştirme, bir dizini silme, içeriğini getirme ve mevcut dizini tanımlama için fonksiyonlar sağlar.

```py
# modülü içe aktarma
import os
# Bir dizin oluşturma
os.mkdir('directory_name')
# Mevcut dizini değiştirme
os.chdir('path')
# Mevcut çalışma dizinini alma
os.getcwd()
# Dizini silme
os.rmdir()
```

### Sys Modülü

`sys` modülü, Python çalışma zamanı (runtime) ortamının farklı bölümlerini yönetmek için kullanılan fonksiyonlar ve değişkenler sağlar. `sys.argv` fonksiyonu, bir Python betiğine gönderilen komut satırı argümanlarının bir listesini döndürür. Bu listedeki 0 indeksli öğe her zaman betiğin adıdır; 1 indeksli öğe ise komut satırından gönderilen argümandır.

Örnek bir `script.py` dosyası:

```py
import sys
#print(sys.argv[0], argv[1],sys.argv[2])  # bu satır şunu yazdırır: dosya_adı argüman1 argüman2
print('Welcome {}. Enjoy  {} challenge!'.format(sys.argv[1], sys.argv[2]))
```

Şimdi bu betiğin nasıl çalıştığını görmek için komut satırına şunu yazdım:

```sh
python script.py Asabeneh 30DaysOfPython
```

Sonuç:

```sh
Welcome Asabeneh. Enjoy  30DayOfPython challenge! 
```

Bazı kullanışlı `sys` komutları:

```py
# sys'ten çıkmak için
sys.exit()
# Alabileceği en büyük tam sayı değişkenini öğrenmek için
sys.maxsize
# Ortam yolunu (path) öğrenmek için
sys.path
# Kullandığınız Python sürümünü öğrenmek için
sys.version
```

### Statistics Modülü

`statistics` modülü, sayısal verilerin matematiksel istatistikleri için fonksiyonlar sağlar. Bu modülde tanımlanan popüler istatistiksel fonksiyonlar: _mean_, _median_, _mode_, _stdev_ vb.

```py
from statistics import * # tüm statistics fonksiyonlarını içe aktarma
ages = [20, 20, 4, 24, 25, 22, 26, 20, 23, 22, 26]
print(mean(ages))       # ~22.9
print(median(ages))     # 23
print(mode(ages))       # 20
print(stdev(ages))      # ~2.3
```

### Math Modülü

Pek çok matematiksel işlem ve sabit içeren modüldür.

```py
import math
print(math.pi)           # 3.141592653589793, pi sabiti
print(math.sqrt(2))      # 1.4142135623730951, karekök
print(math.pow(2, 3))    # 8.0, üs alma fonksiyonu
print(math.floor(9.81))  # 9, aşağı yuvarlama
print(math.ceil(9.81))   # 10, yukarı yuvarlama
print(math.log10(100))   # 2, 10 tabanında logaritma
```

Şimdi, matematiksel hesaplamalar yapmamıza yardımcı olabilecek pek çok fonksiyon içeren *math* modülünü içe aktardık. Modülün hangi fonksiyonlara sahip olduğunu kontrol etmek için _help(math)_ veya _dir(math)_ kullanabiliriz. Bu, modüldeki mevcut fonksiyonları görüntüleyecektir. Modülden yalnızca belirli bir fonksiyonu içe aktarmak istiyorsak şu şekilde içe aktarırız:

```py
from math import pi
print(pi)
```

Aynı anda birden fazla fonksiyonu içe aktarmak da mümkündür:

```py

from math import pi, sqrt, pow, floor, ceil, log10
print(pi)                 # 3.141592653589793
print(sqrt(2))            # 1.4142135623730951
print(pow(2, 3))          # 8.0
print(floor(9.81))        # 9
print(ceil(9.81))         # 10
print(math.log10(100))    # 2

```

Ancak `math` modülündeki tüm fonksiyonları içe aktarmak istiyorsak `*` kullanabiliriz.

```py
from math import *
print(pi)                  # 3.141592653589793, pi sabiti
print(sqrt(2))             # 1.4142135623730951, karekök
print(pow(2, 3))           # 8.0, üs alma
print(floor(9.81))         # 9, aşağı yuvarlama
print(ceil(9.81))          # 10, yukarı yuvarlama
print(math.log10(100))     # 2
```

İçe aktarırken fonksiyonun veya sabitin adını da yeniden adlandırabiliriz.

```py
from math import pi as  PI
print(PI) # 3.141592653589793
```

### String Modülü

`string` modülü pek çok amaç için kullanışlı bir modüldür. Aşağıdaki örnek `string` modülünün bazı kullanımlarını göstermektedir.

```py
import string
print(string.ascii_letters) # abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ
print(string.digits)        # 0123456789
print(string.punctuation)   # !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
```

### Random Modülü

Artık modülleri içe aktarmaya aşinasınız. İyice pekiştirmek için bir içe aktarma işlemi daha yapalım. Bize 0 ile 0.9999.... arasında rastgele bir sayı veren _random_ modülünü içe aktaralım. _random_ modülünün pek çok fonksiyonu vardır ancak bu bölümde yalnızca _random_ ve _randint_ kullanacağız.

```py
from random import random, randint
print(random())   # herhangi bir argüman almaz; 0 ile 0.9999 arasında bir değer döndürür
print(randint(5, 20)) # [5, 20] aralığında (her ikisi de dahil) rastgele bir tam sayı döndürür
```

🌕 Çok iyi ilerliyorsunuz. Devam edin! 12. gün görevlerini az önce tamamladınız ve mükemmelliğe giden yolda 12 adım öndesiniz. Şimdi beyniniz ve kaslarınız için biraz alıştırma yapın.

## 💻 Alıştırmalar: 12. Gün

### Alıştırmalar: Seviye 1

1. Altı haneli/karakterli bir `random_user_id` üreten bir fonksiyon yazın.
   ```py
     print(random_user_id()) 
     '1ee33d'
   ```
2. Önceki görevi değiştirin. `user_id_gen_by_user` adında bir fonksiyon bildirin. Herhangi bir parametre almasın ancak `input()` kullanarak iki girdi alsın. Girdilerden biri karakter sayısı, ikincisi ise üretilmesi gereken kimlik (ID) sayısı olsun.

```py
print(user_id_gen_by_user()) # kullanıcı girdisi: 5 5
#çıktı:
#kcsy2
#SMFYb
#bWmeq
#ZXOYh
#2Rgxf
   
print(user_id_gen_by_user()) # 16 5
#1GCSgPLMaBAVQZ26
#YD7eFwNQKNs7qXaT
#ycArC5yrRupyG00S
#UbGxOFI7UXSWAyKN
#dIV0SSUTgAdKwStr
```

3. `rgb_color_gen` adında bir fonksiyon yazın. RGB renkleri üretecektir (her biri 0 ile 255 arasında değişen 3 değer).

```py
print(rgb_color_gen())
# rgb(125,244,255) - çıktı bu biçimde olmalıdır
```

### Alıştırmalar: Seviye 2

1. Bir dizide (listede) istenilen sayıda onaltılık (hexadecimal) renk döndüren `list_of_hexa_colors` adında bir fonksiyon yazın (`#` işaretinden sonra yazılan altı onaltılık karakter. Onaltılık sayı sistemi 16 sembolden oluşur: 0-9 ve alfabenin ilk 6 harfi a-f. Çıktı örnekleri için aşağıdaki göreve bakın).
2. Bir dizide istenilen sayıda RGB rengi döndüren `list_of_rgb_colors` adında bir fonksiyon yazın.
3. İstenilen sayıda hexa veya rgb rengi üretebilen `generate_colors` adında bir fonksiyon yazın.

```py
   generate_colors('hexa', 3) # ['#a3e12f','#03ed55','#eb3d2b'] 
   generate_colors('hexa', 1) # ['#b334ef']
   generate_colors('rgb', 3)  # ['rgb(5, 55, 175','rgb(50, 105, 100','rgb(15, 26, 80'] 
   generate_colors('rgb', 1)  # ['rgb(33,79, 176)']
```

### Alıştırmalar: Seviye 3

1. Fonksiyonunuza `shuffle_list` adını verin; parametre olarak bir liste alsın ve karıştırılmış bir liste döndürsün.
2. 0-9 aralığında yedi rastgele sayıdan oluşan bir dizi döndüren bir fonksiyon yazın. Tüm sayılar benzersiz (unique) olmalıdır.

🎉 TEBRİKLER! 🎉

[<< 11. Gün](../11_Day_Functions/11_functions.md) | [13. Gün >>](../13_Day_List_comprehension/13_list_comprehension.md)
