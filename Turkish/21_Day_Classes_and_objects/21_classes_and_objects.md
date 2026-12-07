<div align="center">
  <h1> 30 Günde Python: 21. Gün - Sınıflar ve Nesneler (Classes and Objects)</h1>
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

[<< 20. Gün](../20_Day_Python_package_manager/20_python_package_manager.md) | [22. Gün >>](../22_Day_Web_scraping/22_web_scraping.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 21. Gün](#-21-gün)
  - [Sınıflar ve Nesneler (Classes and Objects)](#sınıflar-ve-nesneler-classes-and-objects)
    - [Sınıf Oluşturma](#sınıf-oluşturma)
    - [Nesne Oluşturma](#nesne-oluşturma)
    - [Sınıf Yapıcısı (Constructor)](#sınıf-yapıcısı-constructor)
    - [Nesne Metotları](#nesne-metotları)
    - [Nesne Varsayılan Metotları](#nesne-varsayılan-metotları)
    - [Sınıfın Varsayılan Değerlerini Değiştiren Metotlar](#sınıfın-varsayılan-değerlerini-değiştiren-metotlar)
    - [Kalıtım (Inheritance)](#kalıtım-inheritance)
    - [Üst Sınıf Metodunu Ezme (Overriding)](#üst-sınıf-metodunu-ezme-overriding)
  - [💻 Alıştırmalar: 21. Gün](#-alıştırmalar-21-gün)
    - [Alıştırmalar: Seviye 1](#alıştırmalar-seviye-1)
    - [Alıştırmalar: Seviye 2](#alıştırmalar-seviye-2)

# 📘 21. Gün

## Sınıflar ve Nesneler (Classes and Objects)

Python, nesne yönelimli bir programlama dilidir. Python'daki her şey özellikleri (properties) ve metotları (methods) olan birer nesnedir. Bir programda kullanılan sayı, karakter dizisi, liste, sözlük, demet, küme vb. her yapı karşılık gelen yerleşik bir sınıfın nesnesidir. Bir nesne oluşturmak için sınıf (*class*) oluştururuz. Sınıf, bir nesne yapıcısı ya da nesneler oluşturmak için kullanılan bir "şablon" (*blueprint*) gibidir. Bir nesne oluşturmak için sınıftan örnek (*instance*) üretiriz. Sınıf, nesnenin niteliklerini ve davranışını tanımlarken; nesne ise sınıfı temsil eder.

Bu maratonun en başından beri farkında olmadan sınıflar ve nesnelerle çalışıyoruz. Bir Python programındaki her öğe bir sınıfın nesnesidir.
Python'da her şeyin bir sınıf olup olmadığını kontrol edelim:

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> num = 10
>>> type(num)
<class 'int'>
>>> string = 'string'
>>> type(string)
<class 'str'>
>>> boolean = True
>>> type(boolean)
<class 'bool'>
>>> lst = []
>>> type(lst)
<class 'list'>
>>> tpl = ()
>>> type(tpl)
<class 'tuple'>
>>> set1 = set()
>>> type(set1)
<class 'set'>
>>> dct = {}
>>> type(dct)
<class 'dict'>
```

### Sınıf Oluşturma

Bir sınıf oluşturmak için **class** anahtar kelimesine, ardından sınıf adına ve iki nokta üst üste (`:`) işaretine ihtiyacımız vardır. Sınıf adı **CamelCase** (her kelimenin ilk harfi büyük) biçiminde yazılmalıdır.

```sh
# söz dizimi
class ClassName:
  kodlar buraya yazılır
```

**Örnek:**

```py
class Person:
  pass
print(Person)
```

```sh
<__main__.Person object at 0x10804e510>
```

### Nesne Oluşturma

Sınıfı çağırarak bir nesne oluşturabiliriz.

```py
p = Person()
print(p)
```

### Sınıf Yapıcısı (Constructor)

Yukarıdaki örneklerde `Person` sınıfından bir nesne oluşturduk. Ancak yapıcısı (*constructor*) olmayan bir sınıf gerçek uygulamalarda pek kullanışlı değildir. Sınıfımızı daha kullanışlı hale getirmek için yapıcı fonksiyon kullanalım. Java veya JavaScript'teki yapıcı fonksiyon gibi Python'un da yerleşik bir **__init__**() yapıcı fonksiyonu vardır. **__init__** yapıcı fonksiyonu, sınıfın o anki örneğine (*instance*) bir referans olan `self` parametresine sahiptir.
**Örnekler:**

```py
class Person:
      def __init__ (self, name):
        # self, parametrenin sınıfa bağlanmasını sağlar
          self.name =name

p = Person('Asabeneh')
print(p.name)
print(p)
```

```sh
# çıktı
Asabeneh
<__main__.Person object at 0x2abf46907e80>
```

Yapıcı fonksiyona daha fazla parametre ekleyelim.

```py
class Person:
      def __init__(self, firstname, lastname, age, country, city):
          self.firstname = firstname
          self.lastname = lastname
          self.age = age
          self.country = country
          self.city = city


p = Person('Asabeneh', 'Yetayeh', 250, 'Finland', 'Helsinki')
print(p.firstname)
print(p.lastname)
print(p.age)
print(p.country)
print(p.city)
```

```sh
# çıktı
Asabeneh
Yetayeh
250
Finland
Helsinki
```

### Nesne Metotları

Nesnelerin metotları olabilir. Metotlar, nesneye ait olan fonksiyonlardır.

**Örnek:**

```py
class Person:
      def __init__(self, firstname, lastname, age, country, city):
          self.firstname = firstname
          self.lastname = lastname
          self.age = age
          self.country = country
          self.city = city
      def person_info(self):
        return f'{self.firstname} {self.lastname} is {self.age} years old. He lives in {self.city}, {self.country}'

p = Person('Asabeneh', 'Yetayeh', 250, 'Finland', 'Helsinki')
print(p.person_info())
```

```sh
# çıktı
Asabeneh Yetayeh is 250 years old. He lives in Helsinki, Finland
```

### Nesne Varsayılan Metotları

Bazen nesne metotlarınız için varsayılan değerlere sahip olmak isteyebilirsiniz. Yapıcıdaki parametrelere varsayılan değerler verirsek, sınıfımızı parametresiz çağırdığımızda veya örneklediğimizde oluşabilecek hataları önleyebiliriz. Nasıl göründüğüne bakalım:

**Örnek:**

```py
class Person:
      def __init__(self, firstname='Asabeneh', lastname='Yetayeh', age=250, country='Finland', city='Helsinki'):
          self.firstname = firstname
          self.lastname = lastname
          self.age = age
          self.country = country
          self.city = city

      def person_info(self):
        return f'{self.firstname} {self.lastname} is {self.age} years old. He lives in {self.city}, {self.country}.'

p1 = Person()
print(p1.person_info())
p2 = Person('John', 'Doe', 30, 'Nomanland', 'Noman city')
print(p2.person_info())
```

```sh
# çıktı
Asabeneh Yetayeh is 250 years old. He lives in Helsinki, Finland.
John Doe is 30 years old. He lives in Noman city, Nomanland.
```

### Sınıfın Varsayılan Değerlerini Değiştiren Metotlar

Aşağıdaki örnekte `Person` sınıfında tüm yapıcı parametrelerinin varsayılan değerleri vardır. Buna ek olarak bir metot aracılığıyla erişebileceğimiz `skills` parametresi (özelliği) bulunmaktadır. `skills` listesine yetenek eklemek için `add_skill` metodunu oluşturalım.

```py
class Person:
      def __init__(self, firstname='Asabeneh', lastname='Yetayeh', age=250, country='Finland', city='Helsinki'):
          self.firstname = firstname
          self.lastname = lastname
          self.age = age
          self.country = country
          self.city = city
          self.skills = []

      def person_info(self):
        return f'{self.firstname} {self.lastname} is {self.age} years old. He lives in {self.city}, {self.country}.'
      def add_skill(self, skill):
          self.skills.append(skill)

p1 = Person()
print(p1.person_info())
p1.add_skill('HTML')
p1.add_skill('CSS')
p1.add_skill('JavaScript')
p2 = Person('John', 'Doe', 30, 'Nomanland', 'Noman city')
print(p2.person_info())
print(p1.skills)
print(p2.skills)
```

```sh
# çıktı
Asabeneh Yetayeh is 250 years old. He lives in Helsinki, Finland.
John Doe is 30 years old. He lives in Noman city, Nomanland.
['HTML', 'CSS', 'JavaScript']
[]
```

### Kalıtım (Inheritance)

Kalıtımı (*inheritance*) kullanarak üst sınıfın (*parent class*) kodunu yeniden kullanabiliriz. Kalıtım, üst sınıftaki tüm metotları ve özellikleri miras alan bir sınıf tanımlamamıza olanak tanır. Üst sınıf (*parent*, *super* veya *base class*), tüm metotları ve özellikleri veren sınıftır. Alt sınıf (*child class*) ise başka bir sınıftan yani üst sınıftan miras alan sınıftır.
`Person` sınıfından miras alarak bir `Student` sınıfı oluşturalım.

```py
class Student(Person):
    pass


s1 = Student('Eyob', 'Yetayeh', 30, 'Finland', 'Helsinki')
s2 = Student('Lidiya', 'Teklemariam', 28, 'Finland', 'Espoo')
print(s1.person_info())
s1.add_skill('JavaScript')
s1.add_skill('React')
s1.add_skill('Python')
print(s1.skills)

print(s2.person_info())
s2.add_skill('Organizing')
s2.add_skill('Marketing')
s2.add_skill('Digital Marketing')
print(s2.skills)

```

```sh
# çıktı
Eyob Yetayeh is 30 years old. He lives in Helsinki, Finland.
['JavaScript', 'React', 'Python']
Lidiya Teklemariam is 28 years old. He lives in Espoo, Finland.
['Organizing', 'Marketing', 'Digital Marketing']
```

Alt sınıfta **__init__**() yapıcısını çağırmadık. Onu çağırmasak bile üst sınıftaki tüm özelliklere erişmeye devam edebiliriz. Ancak yapıcıyı tanımlarsak _super_ fonksiyonunu çağırarak üst sınıfın özelliklerine erişebiliriz.
Alt sınıfa yeni bir metot ekleyebilir veya alt sınıfta aynı metot adını oluşturarak üst sınıfın metotlarını ezebiliriz (*override*). **__init__**() fonksiyonunu eklediğimizde alt sınıf artık üst sınıfın **__init__**() fonksiyonunu doğrudan miras almaz.

### Üst Sınıf Metodunu Ezme (Overriding)

```py
class Student(Person):
    def __init__ (self, firstname='Asabeneh', lastname='Yetayeh',age=250, country='Finland', city='Helsinki', gender='male'):
        self.gender = gender
        super().__init__(firstname, lastname,age, country, city)
    def person_info(self):
        gender = 'He' if self.gender =='male' else 'She'
        return f'{self.firstname} {self.lastname} is {self.age} years old. {gender} lives in {self.city}, {self.country}.'

s1 = Student('Eyob', 'Yetayeh', 30, 'Finland', 'Helsinki','male')
s2 = Student('Lidiya', 'Teklemariam', 28, 'Finland', 'Espoo', 'female')
print(s1.person_info())
s1.add_skill('JavaScript')
s1.add_skill('React')
s1.add_skill('Python')
print(s1.skills)

print(s2.person_info())
s2.add_skill('Organizing')
s2.add_skill('Marketing')
s2.add_skill('Digital Marketing')
print(s2.skills)
```

```sh
Eyob Yetayeh is 30 years old. He lives in Helsinki, Finland.
['JavaScript', 'React', 'Python']
Lidiya Teklemariam is 28 years old. She lives in Espoo, Finland.
['Organizing', 'Marketing', 'Digital Marketing']
```

Üst sınıftaki metotları ve özellikleri otomatik olarak miras almak için yerleşik `super()` fonksiyonunu veya üst sınıf adı olan `Person`'ı kullanabiliriz. Yukarıdaki örnekte üst sınıfın metodunu ezdik (*override*). Alt sınıf metodunun farklı bir özelliği vardır: cinsiyetin erkek (`male`) mi yoksa kadın (`female`) mı olduğunu belirleyip uygun zamiri (`He`/`She`) atayabilmektedir.

🌕 Artık programlamanın süper gücüyle tamamen dolusunuz. Şimdi zihninizi ve becerilerinizi geliştirmek için biraz alıştırma yapın.

## 💻 Alıştırmalar: 21. Gün

### Alıştırmalar: Seviye 1

1. Python'da _statistics_ adlı bir modül bulunur ve tüm istatistiksel hesaplamaları yapmak için bu modülü kullanabiliriz. Ancak fonksiyon oluşturmayı ve fonksiyonları yeniden kullanmayı öğrenmek için bir örneklemin merkezi eğilim ölçülerini (ortalama, ortanca, tepe değer/mod) ve değişkenlik ölçülerini (açıklık/menzil, varyans, standart sapma) hesaplayan bir program geliştirmeyi deneyelim. Bu ölçülere ek olarak örneklemin minimum, maksimum, eleman sayısı (`count`), yüzdelik dilim (`percentile`) ve frekans dağılımını bulun. `Statistics` adında bir sınıf oluşturabilir ve istatistiksel hesaplamaları yapan tüm fonksiyonları `Statistics` sınıfının metotları olarak tanımlayabilirsiniz. Aşağıdaki çıktıyı inceleyin.

```py
ages = [31, 26, 34, 37, 27, 26, 32, 32, 26, 27, 27, 24, 32, 33, 27, 25, 26, 38, 37, 31, 34, 24, 33, 29, 26]

print('Count:', data.count()) # 25
print('Sum: ', data.sum()) # 744
print('Min: ', data.min()) # 24
print('Max: ', data.max()) # 38
print('Range: ', data.range()) # 14
print('Mean: ', data.mean()) # 30
print('Median: ', data.median()) # 29
print('Mode: ', data.mode()) # {'mode': 26, 'count': 5}
print('Standard Deviation: ', data.std()) # 4.2
print('Variance: ', data.var()) # 17.5
print('Frequency Distribution: ', data.freq_dist()) # [(20.0, 26), (16.0, 27), (12.0, 32), (8.0, 37), (8.0, 34), (8.0, 33), (8.0, 31), (8.0, 24), (4.0, 38), (4.0, 29), (4.0, 25)]
```

```sh
# çıktınız şu şekilde görünmelidir
print(data.describe())
Count: 25
Sum:  744
Min:  24
Max:  38
Range:  14
Mean:  30
Median:  29
Mode:  (26, 5)
Variance:  17.5
Standard Deviation:  4.2
Frequency Distribution: [(20.0, 26), (16.0, 27), (12.0, 32), (8.0, 37), (8.0, 34), (8.0, 33), (8.0, 31), (8.0, 24), (4.0, 38), (4.0, 29), (4.0, 25)]
```

### Alıştırmalar: Seviye 2

1. `PersonAccount` adında bir sınıf oluşturun. `firstname`, `lastname`, `incomes`, `expenses` özelliklerine ve `total_income`, `total_expense`, `account_info`, `add_income`, `add_expense` ile `account_balance` metotlarına sahip olsun. `incomes`, gelirlerden ve açıklamalarından oluşan bir kümedir. Aynı durum `expenses` (giderler) için de geçerlidir.

🎉 TEBRİKLER! 🎉

[<< 20. Gün](../20_Day_Python_package_manager/20_python_package_manager.md) | [22. Gün >>](../22_Day_Web_scraping/22_web_scraping.md)
