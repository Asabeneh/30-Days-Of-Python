<div align="center">
  <h1> 30 Günde Python: 20. Gün - Python Paket Yöneticisi (PIP)</h1>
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

[<< 19. Gün](../19_Day_File_handling/19_file_handling.md) | [21. Gün >>](../21_Day_Classes_and_objects/21_classes_and_objects.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 20. Gün](#-20-gün)
  - [Python PIP - Python Paket Yöneticisi](#python-pip---python-paket-yöneticisi)
    - [PIP Nedir?](#pip-nedir)
    - [PIP Kurulumu](#pip-kurulumu)
    - [pip Kullanarak Paket Kurma](#pip-kullanarak-paket-kurma)
    - [Paketleri Kaldırma](#paketleri-kaldırma)
    - [Paket Listesi](#paket-listesi)
    - [Paket Bilgilerini Gösterme](#paket-bilgilerini-gösterme)
    - [PIP Freeze](#pip-freeze)
    - [URL'den Okuma](#urlden-okuma)
    - [Paket Oluşturma](#paket-oluşturma)
    - [Paketler Hakkında Ek Bilgiler](#paketler-hakkında-ek-bilgiler)
  - [Alıştırmalar: 20. Gün](#alıştırmalar-20-gün)

# 📘 20. Gün

## Python PIP - Python Paket Yöneticisi

### PIP Nedir?

PIP, *Preferred Installer Program* (Tercih Edilen Kurulum Programı) ifadesinin kısaltmasıdır. Farklı Python paketlerini kurmak için _pip_ kullanırız.
Paket, bir veya daha fazla modülü ya da başka paketleri içerebilen bir Python modülüdür. Uygulamamıza kurabildiğimiz bir modül veya modüller bütünü bir pakettir.
Programlamada her yardımcı programı sıfırdan yazmak zorunda değiliz; bunun yerine paketleri kurar ve uygulamalarımıza içe aktarırız (`import`).

### PIP Kurulumu

Henüz `pip` kurmadıysanız şimdi kuralım. Terminalinize veya komut isteminize gidin ve aşağıdaki komutu kopyalayıp yapıştırın:

```sh
asabeneh@Asabeneh:~$ pip install pip
```

`pip`'in kurulu olup olmadığını şu komutu yazarak kontrol edin:

```sh
pip --version
```

```py
asabeneh@Asabeneh:~$ pip --version
pip 21.1.3 from /usr/local/lib/python3.7/site-packages/pip (python 3.9.6)
```

Gördüğünüz gibi ben `pip` 21.1.3 sürümünü kullanıyorum; bunun biraz altında veya üstünde bir sürüm numarası görüyorsanız `pip` bilgisayarınızda kurulu demektir.

Şimdi Python topluluğunda farklı amaçlar için kullanılan bazı paketlere göz atalım. Farklı uygulamalarda kullanılmak üzere çok sayıda paketin mevcut olduğunu bilmenizde fayda var.

### pip Kullanarak Paket Kurma

Sayısal Python (*numeric python*) olarak adlandırılan _numpy_ paketini kurmayı deneyelim. Makine öğrenimi ve veri bilimi topluluğundaki en popüler paketlerden biridir.

- NumPy, Python ile bilimsel hesaplama için temel pakettir. Diğer özelliklerinin yanı sıra şunları içerir:
  - güçlü bir N-boyutlu dizi (array) nesnesi
  - gelişmiş yayılım (*broadcasting*) fonksiyonları
  - C/C++ ve Fortran kodlarını entegre etme araçları
  - kullanışlı doğrusal cebir, Fourier dönüşümü ve rastgele sayı üretme yetenekleri

```sh
asabeneh@Asabeneh:~$ pip install numpy
```

`numpy` kullanmaya başlayalım. Python etkileşimli kabuğunuzu açın, `python` yazın ve ardından `numpy` paketini aşağıdaki gibi içe aktarın:

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> import numpy
>>> numpy.version.version
'1.20.1'
>>> lst = [1, 2, 3,4, 5]
>>> np_arr = numpy.array(lst)
>>> np_arr
array([1, 2, 3, 4, 5])
>>> len(np_arr)
5
>>> np_arr * 2
array([ 2,  4,  6,  8, 10])
>>> np_arr  + 2
array([3, 4, 5, 6, 7])
>>>
```

Pandas; Python programlama dili için yüksek performanslı, kullanımı kolay veri yapıları ve veri analizi araçları sağlayan açık kaynaklı, BSD lisanslı bir kütüphanedir. Şimdi `numpy`'ın ağabeyi olan _pandas_ paketini kuralım:

```sh
asabeneh@Asabeneh:~$ pip install pandas
```

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> import pandas
```

Bu bölüm doğrudan `numpy` veya `pandas` hakkında değildir; burada paketlerin nasıl kurulacağını ve nasıl içe aktarılacağını öğrenmeye çalışıyoruz. Gerekli olduğunda diğer bölümlerde farklı paketlerden bahsedeceğiz.

Herhangi bir web sitesini açmamıza yardımcı olabilecek bir web tarayıcısı modülünü içe aktaralım. Bu modülü kurmamıza gerek yoktur; Python 3 ile birlikte varsayılan olarak kurulu gelir. Örneğin istediğiniz zaman istediğiniz sayıda web sitesini açmak veya bir işlemi zamanlamak isterseniz bu _webbrowser_ modülünü kullanabilirsiniz.

```py
import webbrowser # web sitelerini açmak için web tarayıcısı modülü

# url listesi: python
url_lists = [
    'http://www.python.org',
    'https://www.linkedin.com/in/asabeneh/',
    'https://github.com/Asabeneh',
    'https://twitter.com/Asabeneh',
]

# yukarıdaki web siteleri listesini farklı sekmelerde açar
for url in url_lists:
    webbrowser.open_new_tab(url)
```

### Paketleri Kaldırma

Kurulu paketleri tutmak istemiyorsanız aşağıdaki komutu kullanarak kaldırabilirsiniz.

```sh
pip uninstall packagename
```

### Paket Listesi

Bilgisayarımızda kurulu olan paketleri görmek için `pip` ve ardından `list` komutunu kullanabiliriz.

```sh
pip list
```

### Paket Bilgilerini Gösterme

Bir paket hakkındaki bilgileri göstermek için:

```sh
pip show packagename
```

```sh
asabeneh@Asabeneh:~$ pip show pandas
Name: pandas
Version: 1.2.3
Summary: Powerful data structures for data analysis, time series, and statistics
Home-page: http://pandas.pydata.org
Author: None
Author-email: None
License: BSD
Location: /usr/local/lib/python3.7/site-packages
Requires: python-dateutil, pytz, numpy
Required-by:
```

Daha da fazla ayrıntı istiyorsak `--verbose` eklememiz yeterlidir:

```sh
asabeneh@Asabeneh:~$ pip show --verbose pandas
Name: pandas
Version: 1.2.3
Summary: Powerful data structures for data analysis, time series, and statistics
Home-page: http://pandas.pydata.org
Author: None
Author-email: None
License: BSD
Location: /usr/local/lib/python3.7/site-packages
Requires: numpy, pytz, python-dateutil
Required-by:
Metadata-Version: 2.1
Installer: pip
Classifiers:
  Development Status :: 5 - Production/Stable
  Environment :: Console
  Operating System :: OS Independent
  Intended Audience :: Science/Research
  Programming Language :: Python
  Programming Language :: Python :: 3
  Programming Language :: Python :: 3.5
  Programming Language :: Python :: 3.6
  Programming Language :: Python :: 3.7
  Programming Language :: Python :: 3.8
  Programming Language :: Cython
  Topic :: Scientific/Engineering
Entry-points:
  [pandas_plotting_backends]
  matplotlib = pandas:plotting._matplotlib
```

### PIP Freeze

Kurulu Python paketlerini sürümleriyle birlikte üretir ve çıktısı bir gereksinimler (`requirements`) dosyasında kullanılmaya uygundur. `requirements.txt` dosyası, bir Python projesinde kurulu olan tüm Python paketlerini içermesi gereken dosyadır.

```sh
asabeneh@Asabeneh:~$ pip freeze
docutils==0.11
Jinja2==2.7.2
MarkupSafe==0.19
Pygments==1.6
Sphinx==1.2.2
```

`pip freeze` komutu bize kullanılan, kurulu olan paketleri ve sürümlerini verdi. Bunu dağıtım (deployment) aşamasında `requirements.txt` dosyasıyla birlikte kullanırız.

### URL'den Okuma

Artık yerel bilgisayarınızda bulunan bir dosyayı nasıl okuyacağınızı veya dosyaya nasıl yazacağınızı biliyorsunuz. Bazen URL kullanarak bir web sitesinden veya bir API'den veri okumak isteriz.
API, *Application Program Interface* (Uygulama Programlama Arayüzü) ifadesinin kısaltmasıdır. Sunucular arasında ağırlıklı olarak JSON verisi şeklinde yapılandırılmış veri alışverişi yapmanın bir yoludur. Ağ bağlantısı açmak için _requests_ adlı bir pakete ihtiyacımız vardır; bu paket ağ bağlantısı açmamıza ve CRUD (*create, read, update, delete* - oluşturma, okuma, güncelleme ve silme) işlemlerini gerçekleştirmemize olanak tanır. Bu bölümde CRUD işlemlerinin yalnızca okuma veya veri çekme (*get*) kısmını ele alacağız.

_requests_ paketini kuralım:

```py
asabeneh@Asabeneh:~$ pip install requests
```

_requests_ modülünde _get_, _status_code_, _headers_, _text_ ve _json_ metotlarını/özelliklerini göreceğiz:
  - _get()_: Bir ağ bağlantısı açmak ve URL'den veri çekmek için kullanılır; bir yanıt (`response`) nesnesi döndürür.
  - _status_code_: Veriyi çektikten sonra işlemin durumunu (başarılı, hata vb.) kontrol edebiliriz.
  - _headers_: Başlık (header) türlerini kontrol etmek için kullanılır.
  - _text_: Çekilen `response` nesnesinden metni çıkarmak için kullanılır.
  - _json_: JSON verisini çıkarmak için kullanılır.

Şu web sitesinden bir `txt` dosyası okuyalım: https://www.w3.org/TR/PNG/iso_8859-1.txt.

```py
import requests # requests modülünü içe aktarma

url = 'https://www.w3.org/TR/PNG/iso_8859-1.txt' # bir web sitesindeki metin

response = requests.get(url) # ağ bağlantısı açma ve veri çekme
print(response)
print(response.status_code) # durum kodu, başarılı: 200
print(response.headers)     # başlık (headers) bilgileri
print(response.text) # sayfadaki tüm metni verir
```

```sh
<Response [200]>
200
{'date': 'Sun, 08 Dec 2019 18:00:31 GMT', 'last-modified': 'Fri, 07 Nov 2003 05:51:11 GMT', 'etag': '"17e9-3cb82080711c0;50c0b26855880-gzip"', 'accept-ranges': 'bytes', 'cache-control': 'max-age=31536000', 'expires': 'Mon, 07 Dec 2020 18:00:31 GMT', 'vary': 'Accept-Encoding', 'content-encoding': 'gzip', 'access-control-allow-origin': '*', 'content-length': '1616', 'content-type': 'text/plain', 'strict-transport-security': 'max-age=15552000; includeSubdomains; preload', 'content-security-policy': 'upgrade-insecure-requests'}
```

- Şimdi bir API'den veri okuyalım. API, *Application Program Interface* (Uygulama Programlama Arayüzü) anlamına gelir. Sunucular arasında ağırlıklı olarak JSON verisi şeklinde yapılandırılmış veri alışverişi yapmanın bir yoludur. Bir API örneği: https://restcountries.eu/rest/v2/all. Bu API'yi _requests_ modülünü kullanarak okuyalım.

```py
import requests
url = 'https://restcountries.eu/rest/v2/all'  # ülkeler api'si
response = requests.get(url)  # ağ bağlantısı açma ve veri çekme
print(response) # yanıt (response) nesnesi
print(response.status_code)  # durum kodu, başarılı: 200
countries = response.json()
print(countries[:1])  # yalnızca ilk ülkeyi dilimledik, tüm ülkeleri görmek için dilimlemeyi kaldırın
```

```sh
<Response [200]>
200
[{'alpha2Code': 'AF',
  'alpha3Code': 'AFG',
  'altSpellings': ['AF', 'Afġānistān'],
  'area': 652230.0,
  'borders': ['IRN', 'PAK', 'TKM', 'UZB', 'TJK', 'CHN'],
  'callingCodes': ['93'],
  'capital': 'Kabul',
  'cioc': 'AFG',
  'currencies': [{'code': 'AFN', 'name': 'Afghan afghani', 'symbol': '؋'}],
  'demonym': 'Afghan',
  'flag': 'https://restcountries.eu/data/afg.svg',
  'gini': 27.8,
  'languages': [{'iso639_1': 'ps',
                 'iso639_2': 'pus',
                 'name': 'Pashto',
                 'nativeName': 'پښتو'},
                {'iso639_1': 'uz',
                 'iso639_2': 'uzb',
                 'name': 'Uzbek',
                 'nativeName': 'Oʻzbek'},
                {'iso639_1': 'tk',
                 'iso639_2': 'tuk',
                 'name': 'Turkmen',
                 'nativeName': 'Türkmen'}],
  'latlng': [33.0, 65.0],
  'name': 'Afghanistan',
  'nativeName': 'افغانستان',
  'numericCode': '004',
  'population': 27657145,
  'region': 'Asia',
  'regionalBlocs': [{'acronym': 'SAARC',
                     'name': 'South Asian Association for Regional Cooperation',
                     'otherAcronyms': [],
                     'otherNames': []}],
  'subregion': 'Southern Asia',
  'timezones': ['UTC+04:30'],
  'topLevelDomain': ['.af'],
  'translations': {'br': 'Afeganistão',
                   'de': 'Afghanistan',
                   'es': 'Afganistán',
                   'fa': 'افغانستان',
                   'fr': 'Afghanistan',
                   'hr': 'Afganistan',
                   'it': 'Afghanistan',
                   'ja': 'アフガニスタン',
                   'nl': 'Afghanistan',
                   'pt': 'Afeganistão'}}]
```

JSON verisi çekiyorsak `response` nesnesinin _json()_ metodunu kullanırız. `txt`, `html`, `xml` ve diğer dosya biçimleri için _text_ özelliğini kullanabiliriz.

### Paket Oluşturma

Çok sayıdaki dosyayı kolayca bulup yönetebilmek için belirli ölçütlere göre farklı klasörler ve alt klasörler halinde düzenleriz. Bildiğiniz gibi bir modül; sınıflar, fonksiyonlar vb. birden fazla nesne içerebilir. Bir paket ise birbiriyle ilişkili bir veya daha fazla modül içerebilir. Bir paket aslında bir veya daha fazla modül dosyası içeren bir klasördür. Aşağıdaki adımları izleyerek `mypackage` adında bir paket oluşturalım:

`30DaysOfPython` klasörünün içinde `mypackage` adında yeni bir klasör oluşturun.
`mypackage` klasörünün içinde boş bir **__init__**.py dosyası oluşturun.
Aşağıdaki kodlarla `arithmetic.py` ve `greet.py` modüllerini oluşturun:

```py
# mypackage/arithmetics.py
# arithmetics.py
def add_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total


def subtract(a, b):
    return (a - b)


def multiple(a, b):
    return a * b


def division(a, b):
    return a / b


def remainder(a, b):
    return a % b


def power(a, b):
    return a ** b
```

```py
# mypackage/greet.py
# greet.py
def greet_person(firstname, lastname):
    return f'{firstname} {lastname}, welcome to 30DaysOfPython Challenge!'
```

Paketinizin klasör yapısı şu şekilde görünmelidir:

```sh
─ mypackage
    ├── __init__.py
    ├── arithmetic.py
    └── greet.py
```

Şimdi Python etkileşimli kabuğunu açalım ve oluşturduğumuz paketi deneyelim:

```sh
asabeneh@Asabeneh:~/Desktop/30DaysOfPython$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> from mypackage import arithmetics
>>> arithmetics.add_numbers(1, 2, 3, 5)
11
>>> arithmetics.subtract(5, 3)
2
>>> arithmetics.multiple(5, 3)
15
>>> arithmetics.division(5, 3)
1.6666666666666667
>>> arithmetics.remainder(5, 3)
2
>>> arithmetics.power(5, 3)
125
>>> from mypackage import greet
>>> greet.greet_person('Asabeneh', 'Yetayeh')
'Asabeneh Yetayeh, welcome to 30DaysOfPython Challenge!'
>>>
```

Gördüğünüz gibi paketimiz kusursuz çalışıyor. Paket klasörü **__init__**.py adında özel bir dosya içerir; bu dosya paketin içeriğini barındırır. Paket klasörüne **__init__**.py koyduğumuzda Python onu bir paket olarak tanımaya başlar.
**__init__**.py dosyası, diğer Python dosyalarına içe aktarılabilmesi için modüllerindeki belirli kaynakları dışarıya açar. Boş bir **__init__**.py dosyası, bir paket içe aktarıldığında tüm fonksiyonların kullanılabilir olmasını sağlar. Klasörün Python tarafından bir paket olarak tanınması için **__init__**.py dosyası zorunludur.

### Paketler Hakkında Ek Bilgiler

- Veritabanı (Database)
  - SQLAlchemy veya SQLObject - Birçok farklı veritabanı sistemine nesne yönelimli erişim sağlar
    - _pip install SQLAlchemy_
- Web Geliştirme (Web Development)
  - Django - Yüksek seviyeli web çatısı (framework).
    - _pip install django_
  - Flask - Werkzeug ve Jinja 2 tabanlı Python mikro web çatısı. (BSD lisanslıdır)
    - _pip install flask_
- HTML Ayrıştırıcı (HTML Parser)
  - [Beautiful Soup](https://www.crummy.com/software/BeautifulSoup/bs4/doc/) - Ekran/web kazıma gibi hızlı sonuç alınması gereken projeler için tasarlanmış, hatalı işaretlemeleri (bad markup) dahi kabul edebilen HTML/XML ayrıştırıcısı.
    - _pip install beautifulsoup4_
  - PyQuery - jQuery yapısını Python'da uygular; görünüşe göre BeautifulSoup'tan daha hızlıdır.

- XML İşleme (XML Processing)
  - ElementTree - Element tipi; basitleştirilmiş XML bilgi kümeleri gibi hiyerarşik veri yapılarını bellekte saklamak üzere tasarlanmış basit ama esnek bir kapsayıcı nesnedir. --Not: Python 2.5 ve üzeri sürümlerde ElementTree Standart Kütüphane içinde yer alır.
- Grafiksel Kullanıcı Arayüzü (GUI)
  - PyQt - Çapraz platform Qt çatısı için Python bağlantıları (bindings).
  - TkInter - Geleneksel Python kullanıcı arayüzü araç takımı.
- Veri Analizi, Veri Bilimi ve Makine Öğrenimi
  - Numpy: Numpy (*numeric python*), Python'daki en popüler makine öğrenimi ve sayısal hesaplama kütüphanelerinden biri olarak bilinir.
  - Pandas: Yüksek seviyeli veri yapıları ve analiz için çok çeşitli araçlar sunan bir Python veri analizi, veri bilimi ve makine öğrenimi kütüphanesidir.
  - SciPy: SciPy, uygulama geliştiricileri ve mühendisler için bir bilimsel hesaplama ve makine öğrenimi kütüphanesidir. SciPy kütüphanesi optimizasyon, doğrusal cebir, integral, görüntü işleme ve istatistik modülleri içerir.
  - Scikit-Learn: NumPy ve SciPy tabanlıdır. Karmaşık verilerle çalışmak için en iyi kütüphanelerden biri olarak kabul edilir.
  - TensorFlow: Google tarafından geliştirilen bir makine öğrenimi kütüphanesidir.
  - Keras: Python'daki en etkileyici makine öğrenimi kütüphanelerinden biri olarak kabul edilir. Yapay sinir ağlarını ifade etmek için daha kolay bir mekanizma sunar. Keras ayrıca modelleri derlemek, veri kümelerini işlemek, grafikleri görselleştirmek ve çok daha fazlası için en iyi yardımcı araçlardan bazılarını sağlar.
- Ağ (Network):
  - requests: Bir sunucuya istek (*GET, POST, DELETE, PUT*) göndermek için kullanabileceğimiz bir pakettir.
    - _pip install requests_

🌕 Sürekli ilerliyorsunuz ve mükemmelliğe giden yolda 20 adım öndesiniz. Şimdi zihninizi ve becerilerinizi geliştirmek için biraz alıştırma yapın.

## Alıştırmalar: 20. Gün

1. Bu URL'yi okuyun ve en sık geçen 10 kelimeyi bulun: `romeo_and_juliet = 'http://www.gutenberg.org/files/1112/1112.txt'`
2. Kediler API'sini (`cats_api = 'https://api.thecatapi.com/v1/breeds'`) okuyun ve şunları bulun:
   1. Kedilerin metrik birimdeki ağırlıklarının minimum, maksimum, ortalama (*mean*), ortanca (*median*) ve standart sapma değerleri.
   2. Kedilerin yıl cinsinden yaşam sürelerinin minimum, maksimum, ortalama, ortanca ve standart sapma değerleri.
   3. Kedi ırkları ve ülkelerden oluşan bir frekans tablosu oluşturun.
3. [Ülkeler API'sini](https://restcountries.eu/rest/v2/all) okuyun ve şunları bulun:
   1. En büyük 10 ülke
   2. En çok konuşulan 10 dil
   3. Ülkeler API'sindeki toplam dil sayısı
4. UCI, veri bilimi ve makine öğrenimi için veri kümeleri edinilen en yaygın kaynaklardan biridir. UCI sayfasının (https://archive.ics.uci.edu/ml/datasets.php) içeriğini okuyun. Ek kütüphaneler olmadan zor olacağı için `BeautifulSoup4` ile deneyebilirsiniz.

🎉 TEBRİKLER! 🎉

[<< 19. Gün](../19_Day_File_handling/19_file_handling.md) | [21. Gün >>](../21_Day_Classes_and_objects/21_classes_and_objects.md)
