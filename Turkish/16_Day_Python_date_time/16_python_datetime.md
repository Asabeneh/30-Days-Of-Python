<div align="center">
  <h1> 30 Günde Python: 16. Gün - Python Tarih ve Saat (Datetime)</h1>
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

[<< 15. Gün](../15_Day_Python_type_errors/15_python_type_errors.md) | [17. Gün >>](../17_Day_Exception_handling/17_exception_handling.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 16. Gün](#-16-gün)
  - [Python *datetime*](#python-datetime)
    - [*datetime* Bilgilerini Alma](#datetime-bilgilerini-alma)
    - [*strftime* Kullanarak Tarih Çıktısını Biçimlendirme](#strftime-kullanarak-tarih-çıktısını-biçimlendirme)
    - [*strptime* Kullanarak Karakter Dizisini Zamana Dönüştürme](#strptime-kullanarak-karakter-dizisini-zamana-dönüştürme)
    - [*datetime* Modülünden *date* Kullanımı](#datetime-modülünden-date-kullanımı)
    - [Zamanı Temsil Eden *time* Nesneleri](#zamanı-temsil-eden-time-nesneleri)
    - [Zaman Noktaları Arasındaki Farkı Bulma](#zaman-noktaları-arasındaki-farkı-bulma)
    - [*timedelta* Kullanarak Zaman Noktaları Arasındaki Farkı Bulma](#timedelta-kullanarak-zaman-noktaları-arasındaki-farkı-bulma)
  - [💻 Alıştırmalar: 16. Gün](#-alıştırmalar-16-gün)

# 📘 16. Gün

## Python *datetime*

Python, tarih ve saat işlemlerini yönetmek için yerleşik _datetime_ modülüne sahiptir.

```py
import datetime
print(dir(datetime))
['MAXYEAR', 'MINYEAR', '__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__spec__', 'date', 'datetime', 'datetime_CAPI', 'sys', 'time', 'timedelta', 'timezone', 'tzinfo']
```

Yerleşik `dir` veya `help` komutlarıyla belirli bir modüldeki mevcut fonksiyonları öğrenmek mümkündür. Gördüğünüz gibi `datetime` modülünde pek çok fonksiyon ve sınıf vardır; ancak biz _date_, _datetime_, _time_ ve _timedelta_ üzerinde yoğunlaşacağız. Şimdi bunları tek tek inceleyelim.

### *datetime* Bilgilerini Alma

```py
from datetime import datetime
now = datetime.now()
print(now)                      # 2021-07-08 07:34:46.549883
day = now.day                   # 8
month = now.month               # 7
year = now.year                 # 2021
hour = now.hour                 # 7
minute = now.minute             # 38
second = now.second
timestamp = now.timestamp()
print(day, month, year, hour, minute)
print('timestamp', timestamp)
print(f'{day}/{month}/{year}, {hour}:{minute}')  # 8/7/2021, 7:38
```

Zaman damgası (*timestamp* veya Unix zaman damgası), 1 Ocak 1970 UTC tarihinden bu yana geçen saniye sayısıdır.

### *strftime* Kullanarak Tarih Çıktısını Biçimlendirme

```py
from datetime import datetime
new_year = datetime(2020, 1, 1)
print(new_year)      # 2020-01-01 00:00:00
day = new_year.day
month = new_year.month
year = new_year.year
hour = new_year.hour
minute = new_year.minute
second = new_year.second
print(day, month, year, hour, minute) # 1 1 2020 0 0
print(f'{day}/{month}/{year}, {hour}:{minute}')  # 1/1/2020, 0:0

```

*strftime* metodu kullanılarak tarih ve saat biçimlendirilebilir; ilgili dokümantasyona [buradan](https://strftime.org/) ulaşabilirsiniz.

```py
from datetime import datetime
# güncel tarih ve saat
now = datetime.now()
t = now.strftime("%H:%M:%S")
print("time:", t)           # time: 18:21:40
time_one = now.strftime("%m/%d/%Y, %H:%M:%S")
# mm/dd/YY H:M:S formatı (ay/gün/yıl saat:dakika:saniye)
print("time one:", time_one)        # time one: 06/28/2022, 18:21:40
time_two = now.strftime("%d/%m/%Y, %H:%M:%S")
# dd/mm/YY H:M:S formatı (gün/ay/yıl saat:dakika:saniye)
print("time two:", time_two)        # time two: 28/06/2022, 18:21:40
```

```sh
time: 01:05:01
time one: 12/05/2019, 01:05:01
time two: 05/12/2019, 01:05:01
```

Zamanı biçimlendirmek için kullandığımız tüm _strftime_ sembollerini ve bu modüle ait tüm format örneklerini aşağıdaki tabloda bulabilirsiniz.

![strftime](../../images/strftime.png)

### *strptime* Kullanarak Karakter Dizisini Zamana Dönüştürme

Formatı anlamaya yardımcı olan bir [dokümantasyona](https://www.programiz.com/python-programming/datetime/strptime) buradan göz atabilirsiniz.

```py
from datetime import datetime
date_string = "5 December, 2019"
print("date_string =", date_string)     # date_string = 5 December, 2019
date_object = datetime.strptime(date_string, "%d %B, %Y")
print("date_object =", date_object)     # date_object = 2019-12-05 00:00:00
```

```sh
date_string = 5 December, 2019
date_object = 2019-12-05 00:00:00
```

### *datetime* Modülünden *date* Kullanımı

```py
from datetime import date
d = date(2020, 1, 1)
print(d)        # 2020-01-01
print('Current date:', d.today())    # 2019-12-05
# bugünün tarihine ait date nesnesi
today = date.today()
print("Current year:", today.year)   # 2019
print("Current month:", today.month) # 12
print("Current day:", today.day)     # 5
```

### Zamanı Temsil Eden *time* Nesneleri

```py
from datetime import time
# time(hour = 0, minute = 0, second = 0) -> varsayılan saat, dakika, saniye değerleri
a = time()
print("a =", a)     # a = 00:00:00
# time(saat, dakika ve saniye)
b = time(10, 30, 50)
print("b =", b)     # b = 10:30:50
# time(saat, dakika ve saniye - isimli argümanlarla)
c = time(hour=10, minute=30, second=50)
print("c =", c)     # c = 10:30:50
# time(saat, dakika, saniye, mikrosaniye)
d = time(10, 30, 50, 200555)
print("d =", d)     # d = 10:30:50.200555
```

Çıktı:  
a = 00:00:00  
b = 10:30:50  
c = 10:30:50  
d = 10:30:50.200555

### Zaman Noktaları Arasındaki Farkı Bulma

```py
from datetime import date, datetime
today = date(year=2019, month=12, day=5)
new_year = date(year=2020, month=1, day=1)
time_left_for_newyear = new_year - today
# Time left for new year:  27 days, 0:00:00
print('Time left for new year: ', time_left_for_newyear)  # Time left for new year:  27 days, 0:00:00

t1 = datetime(year = 2019, month = 12, day = 5, hour = 0, minute = 59, second = 0)
t2 = datetime(year = 2020, month = 1, day = 1, hour = 0, minute = 0, second = 0)
diff = t2 - t1
print('Time left for new year:', diff) # Time left for new year: 26 days, 23:01:00
```

### *timedelta* Kullanarak Zaman Noktaları Arasındaki Farkı Bulma

```py
from datetime import timedelta
t1 = timedelta(weeks=12, days=10, hours=4, seconds=20)
t2 = timedelta(days=7, hours=5, minutes=3, seconds=30)
t3 = t1 - t2
print("t3 =", t3)
```

```sh
    date_string = 5 December, 2019
    date_object = 2019-12-05 00:00:00
    t3 = 86 days, 22:56:50
```

🌕 Olağanüstüsünüz! Mükemmelliğe giden yolda 16 adım ileridesiniz. Şimdi zihniniz ve kaslarınız için biraz egzersiz yapın.

## 💻 Alıştırmalar: 16. Gün

1. `datetime` modülünden güncel gün, ay, yıl, saat, dakika ve zaman damgası (*timestamp*) bilgilerini alın.
2. Güncel tarihi şu formatı kullanarak biçimlendirin: `"%m/%d/%Y, %H:%M:%S"`
3. Bugün `5 December, 2019`. Bu tarih karakter dizisini zaman nesnesine dönüştürün.
4. Şu an ile yeni yıl arasındaki zaman farkını hesaplayın.
5. 1 Ocak 1970 ile şu an arasındaki zaman farkını hesaplayın.
6. Düşünün, `datetime` modülünü neler için kullanabilirsiniz? Örnekler:
   - Zaman serisi analizi
   - Bir uygulamadaki herhangi bir etkinliğin zaman damgasını almak
   - Bir bloga yazı eklemek

🎉 TEBRİKLER! 🎉

[<< 15. Gün](../15_Day_Python_type_errors/15_python_type_errors.md) | [17. Gün >>](../17_Day_Exception_handling/17_exception_handling.md)
