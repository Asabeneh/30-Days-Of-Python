<div align="center">
  <h1> 30 Günde Python: 11. Gün - Fonksiyonlar (Functions)</h1>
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

[<< 10. Gün](../10_Day_Loops/10_loops.md) | [12. Gün >>](../12_Day_Modules/12_modules.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 11. Gün](#-11-gün)
  - [Fonksiyonlar (Functions)](#fonksiyonlar-functions)
    - [Fonksiyon Tanımlama](#fonksiyon-tanımlama)
    - [Fonksiyon Bildirme ve Çağırma](#fonksiyon-bildirme-ve-çağırma)
    - [Parametresiz Fonksiyon](#parametresiz-fonksiyon)
    - [Değer Döndüren Fonksiyon - Bölüm 1](#değer-döndüren-fonksiyon---bölüm-1)
    - [Parametreli Fonksiyon](#parametreli-fonksiyon)
    - [Anahtar ve Değer ile Argüman Gönderme](#anahtar-ve-değer-ile-argüman-gönderme)
    - [Değer Döndüren Fonksiyon - Bölüm 2](#değer-döndüren-fonksiyon---bölüm-2)
    - [Varsayılan Parametreli Fonksiyon](#varsayılan-parametreli-fonksiyon)
    - [Belirsiz Sayıda Argüman](#belirsiz-sayıda-argüman)
    - [Fonksiyonlarda Varsayılan ve Belirsiz Sayıda Parametre](#fonksiyonlarda-varsayılan-ve-belirsiz-sayıda-parametre)
    - [Sözlük Açma (Dictionary Unpacking)](#sözlük-açma-dictionary-unpacking)
    - [Belirsiz Sayıda İsimlendirilmiş Argüman](#belirsiz-sayıda-i̇simlendirilmiş-argüman)
    - [Başka Bir Fonksiyonun Parametresi Olarak Fonksiyon](#başka-bir-fonksiyonun-parametresi-olarak-fonksiyon)
  - [Görüşleriniz (Testimony)](#görüşleriniz-testimony)
  - [💻 Alıştırmalar: 11. Gün](#-alıştırmalar-11-gün)
    - [Alıştırmalar: Seviye 1](#alıştırmalar-seviye-1)
    - [Alıştırmalar: Seviye 2](#alıştırmalar-seviye-2)
    - [Alıştırmalar: Seviye 3](#alıştırmalar-seviye-3)

# 📘 11. Gün

## Fonksiyonlar (Functions)

Şimdiye kadar pek çok yerleşik Python fonksiyonu gördük. Bu bölümde özel (kullanıcı tanımlı) fonksiyonlara odaklanacağız. Fonksiyon nedir? Fonksiyon yazmaya başlamadan önce fonksiyonun ne olduğunu ve neden onlara ihtiyaç duyduğumuzu öğrenelim.

### Fonksiyon Tanımlama

Fonksiyon, belirli bir görevi yerine getirmek üzere tasarlanmış, yeniden kullanılabilir bir kod bloğu veya programlama ifadeleri bütünüdür. Bir fonksiyon tanımlamak veya bildirmek için Python _def_ anahtar kelimesini sağlar. Fonksiyon tanımlamanın söz dizimi aşağıdadır. Fonksiyonun kod bloğu yalnızca fonksiyon çağrıldığında çalıştırılır.

### Fonksiyon Bildirme ve Çağırma

Bir fonksiyon oluşturduğumuzda buna fonksiyon _bildirme_ (declaring) deriz. Onu kullanmaya başladığımızda ise fonksiyon _çağırma_ (calling veya invoking) deriz. Fonksiyonlar parametreli veya parametresiz olarak bildirilebilir.

```py
# söz dizimi
# Fonksiyon bildirme
def function_name():
    codes
    codes
# Fonksiyon çağırma
function_name()
```

### Parametresiz Fonksiyon

Fonksiyonlar parametre olmadan bildirilebilir.

**Örnek:**

```py
def generate_full_name ():
    first_name = 'Asabeneh'
    last_name = 'Yetayeh'
    space = ' '
    full_name = first_name + space + last_name
    print(full_name)
generate_full_name () # fonksiyon çağırma

def add_two_numbers ():
    num_one = 2
    num_two = 3
    total = num_one + num_two
    print(total)
add_two_numbers()
```

### Değer Döndüren Fonksiyon - Bölüm 1

Fonksiyonlar _return_ ifadesini kullanarak değer döndürür. Bir fonksiyonun `return` ifadesi yoksa varsayılan olarak `None` döndürür. Yukarıdaki fonksiyonları `return` kullanarak yeniden yazalım. Artık fonksiyonu çağırıp yazdırdığımızda fonksiyondan bir değer alıyoruz.

```py
def generate_full_name ():
    first_name = 'Asabeneh'
    last_name = 'Yetayeh'
    space = ' '
    full_name = first_name + space + last_name
    return full_name
print(generate_full_name())

def add_two_numbers ():
    num_one = 2
    num_two = 3
    total = num_one + num_two
    return total
print(add_two_numbers())
```

### Parametreli Fonksiyon

Bir fonksiyona farklı veri türlerini (sayı, karakter dizisi, mantıksal değer, liste, demet, sözlük veya küme) parametre olarak gönderebiliriz.

- Tek Parametre: Fonksiyonumuz bir parametre alıyorsa fonksiyonumuzu bir argümanla çağırmalıyız.

```py
  # söz dizimi
  # Fonksiyon bildirme
  def function_name(parameter):
    codes
    codes
  # Fonksiyon çağırma
  print(function_name(argument))
```

**Örnek:**

```py
def greetings (name):
    message = name + ', welcome to Python for Everyone!'
    return message

print(greetings('Asabeneh'))

def add_ten(num):
    ten = 10
    return num + ten
print(add_ten(90))

def square_number(x):
    return x * x
print(square_number(2))

def area_of_circle (r):
    PI = 3.14
    area = PI * r ** 2
    return area
print(area_of_circle(10))

def sum_of_numbers(n):
    total = 0
    for i in range(n+1):
        total+=i
    return total
print(sum_of_numbers(10)) # 55
print(sum_of_numbers(100)) # 5050
```

- İki Parametre: Bir fonksiyonun bir veya birden fazla parametresi olabilir ya da hiç parametresi olmayabilir. Bir fonksiyon iki veya daha fazla parametre de alabilir. Fonksiyonumuz parametre alıyorsa onu argümanlarla çağırmalıyız. İki parametreli bir fonksiyonu inceleyelim:

```py
  # söz dizimi
  # Fonksiyon bildirme
  def function_name(para1, para2):
    codes
    codes
  # Fonksiyon çağırma
  print(function_name(arg1, arg2))
```

**Örnek:**

```py
def generate_full_name (first_name, last_name):
    space = ' '
      full_name = first_name + space + last_name
      return full_name
print('Full Name: ', generate_full_name('Asabeneh','Yetayeh'))

def sum_two_numbers (num_one, num_two):
    sum = num_one + num_two
    return sum
print('Sum of two numbers: ', sum_two_numbers(1, 9))

def calculate_age (current_year, birth_year):
    age = current_year - birth_year
    return age 

print('Age: ', calculate_age(2021, 1819))

def weight_of_object (mass, gravity):
    weight = str(mass * gravity)+ ' N' # değerin önce karakter dizisine dönüştürülmesi gerekir
    return weight
print('Weight of an object in Newtons: ', weight_of_object(100, 9.81))
```

### Anahtar ve Değer ile Argüman Gönderme

Argümanları anahtar ve değer (isimlendirilmiş argüman) şeklinde gönderirsek argümanların sırası önemli değildir.

```py
# söz dizimi
# Fonksiyon bildirme
def function_name(para1, para2):
    codes
    codes
# Fonksiyon çağırma
print(function_name(para1 = 'John', para2 = 'Doe')) # burada argümanların sırası önemli değildir
```

**Örnek:**

```py
def print_fullname(firstname, lastname):
    space = ' '
    full_name = firstname  + space + lastname
    print(full_name)
print_fullname(firstname = 'Asabeneh', lastname = 'Yetayeh')

def add_two_numbers (num1, num2):
    total = num1 + num2
    return total
print(add_two_numbers(num2 = 3, num1 = 2)) # Sıra önemli değildir
```

### Değer Döndüren Fonksiyon - Bölüm 2

Bir fonksiyonla değer döndürmezsek, fonksiyonumuz varsayılan olarak _None_ döndürür. Bir fonksiyonla değer döndürmek için _return_ anahtar kelimesini ve ardından döndüreceğimiz değişkeni kullanırız. Bir fonksiyondan her türlü veri tipini döndürebiliriz.

- Karakter dizisi (`string`) döndürme:
**Örnek:**

```py
def print_name(firstname):
    return firstname
print_name('Asabeneh') # Asabeneh

def print_full_name(firstname, lastname):
    space = ' '
    full_name = firstname  + space + lastname
    return full_name
print_full_name(firstname='Asabeneh', lastname='Yetayeh')
```

- Sayı döndürme:

**Örnek:**

```py
def add_two_numbers (num1, num2):
    total = num1 + num2
    return total
print(add_two_numbers(2, 3))

def calculate_age (current_year, birth_year):
    age = current_year - birth_year
    return age
print('Age: ', calculate_age(2019, 1819))
```

- Mantıksal değer (`boolean`) döndürme:
  **Örnek:**

```py
def is_even (n):
    if n % 2 == 0:
        return True    # return, tıpkı break gibi fonksiyonun devamındaki yürütmeyi durdurur
    return False
print(is_even(10)) # True
print(is_even(7)) # False
```

- Liste döndürme:
  **Örnek:**

```py
def find_even_numbers(n):
    evens = []
    for i in range(n + 1):
        if i % 2 == 0:
            evens.append(i)
    return evens
print(find_even_numbers(10))
```

### Varsayılan Parametreli Fonksiyon

Bazen fonksiyonu tanımlarken parametrelere varsayılan değerler veririz. Fonksiyonu çağırırken argüman göndermezsek bu varsayılan değerler kullanılır.

```py
# söz dizimi
# Fonksiyon bildirme
def function_name(param = value):
    codes
    codes
# Fonksiyon çağırma
function_name()
function_name(arg)
```

**Örnek:**

```py
def greetings (name = 'Peter'):
    message = name + ', welcome to Python for Everyone!'
    return message
print(greetings())
print(greetings('Asabeneh'))

def generate_full_name (first_name = 'Asabeneh', last_name = 'Yetayeh'):
    space = ' '
    full_name = first_name + space + last_name
    return full_name

print(generate_full_name())
print(generate_full_name('David','Smith'))

def calculate_age (birth_year,current_year = 2021):
    age = current_year - birth_year
    return age 
print('Age: ', calculate_age(1821))

def weight_of_object (mass, gravity = 9.81):
    weight = str(mass * gravity)+ ' N' # değerin önce karakter dizisine dönüştürülmesi gerekir
    return weight
print('Weight of an object in Newtons: ', weight_of_object(100)) # 9.81 - Dünya yüzeyindeki ortalama yerçekimi ivmesi
print('Weight of an object in Newtons: ', weight_of_object(100, 1.62)) # Ay yüzeyindeki yerçekimi ivmesi
```

### Belirsiz Sayıda Argüman

Fonksiyonumuza kaç argüman göndereceğimizi bilmiyorsak, parametre adının önüne `*` (yıldız) ekleyerek belirsiz sayıda argüman alabilen bir fonksiyon oluşturabiliriz.

```py
# söz dizimi
# Fonksiyon bildirme
def function_name(*args):
    codes
    codes
# Fonksiyon çağırma
function_name(param1, param2, param3,..)
```

**Örnek:**

```py
def sum_all_nums(*nums):
    total = 0
    for num in nums:
        total += num     # total = total + num ile aynıdır
    return total
print(sum_all_nums(2, 3, 5)) # 10
```

### Fonksiyonlarda Varsayılan ve Belirsiz Sayıda Parametre

```py
def generate_groups (team,*args):
    print(team)
    for i in args:
        print(i) 
generate_groups('Team-1','Asabeneh','Brook','David','Eyob')
```

### Sözlük Açma (Dictionary Unpacking)

İsimlendirilmiş argümanlara sahip bir fonksiyonu, eşleşen anahtar adlarına sahip bir sözlük kullanarak çağırabilirsiniz. Bunu `**` kullanarak yaparsınız.

```py
# 'name' ve 'location' olmak üzere iki argüman alan bir fonksiyon tanımlayın
def greet(name, location):
    # Verilen argümanları kullanarak bir karşılama mesajı yazdırın
    print("Hi there", name, "how is the weather in", location)

# İsimlendirilmiş (keyword) argümanlar kullanarak fonksiyonu çağırın
greet(name="Alice", location="New York")  
# Çıktı: Hi there Alice how is the weather in New York

# Fonksiyonun parametre adlarıyla eşleşen anahtarlara sahip bir sözlük oluşturun
my_dict = {"name": "Alice", "location": "New York"}

# Sözlük açma (dictionary unpacking) kullanarak fonksiyonu çağırın
greet(**my_dict)  
# ** operatörü sözlüğü açarak anahtar-değer çiftlerini
# fonksiyona isimlendirilmiş argümanlar olarak gönderir.
# Çıktı: Hi there Alice how is the weather in New York
```

### Belirsiz Sayıda İsimlendirilmiş Argüman

Ayrıca belirsiz sayıda isimlendirilmiş argüman kabul edecek bir fonksiyon da tanımlayabilirsiniz.

```py
def arbitrary_named_args(**args):
    print("I received an arbitrary number of arguments, totaling", len(args))
    print("They are provided as a dictionary in my function:", type(args))
    print("Let's print them:")
    for k, v in args.items():
        print(" * key:", k, "value:", v)
```

Fonksiyonun ne kabul ettiğini ve ne yaptığını anlamayı zorlaştırdığı için gerekli olmadıkça genellikle bundan kaçının.

### Başka Bir Fonksiyonun Parametresi Olarak Fonksiyon

```py
# Fonksiyonları başka fonksiyonlara parametre olarak gönderebilirsiniz
def square_number (n):
    return n ** n
def do_something(f, x):
    return f(x)
print(do_something(square_number, 3)) # 27
```

🌕 Şimdiye kadar pek çok şey başardınız. Devam edin! 11. gün görevlerini az önce tamamladınız ve mükemmelliğe giden yolda 11 adım öndesiniz. Şimdi beyniniz ve kaslarınız için biraz alıştırma yapın.

## Görüşleriniz (Testimony)

Şimdi Yazar ve 30DaysOfPython hakkındaki düşüncelerinizi ifade etme zamanı. Görüşlerinizi bu [bağlantı](https://testimonial-s3sw.onrender.com/) üzerinden bırakabilirsiniz.

## 💻 Alıştırmalar: 11. Gün

### Alıştırmalar: Seviye 1

1. _add_two_numbers_ adında bir fonksiyon bildirin. İki parametre alsın ve toplamlarını döndürsün.
2. Bir dairenin alanı şu şekilde hesaplanır: `area = π x r x r`. _area_of_circle_ değerini hesaplayan bir fonksiyon yazın.
3. Belirsiz sayıda argüman alan ve tüm argümanları toplayan `add_all_nums` adında bir fonksiyon yazın. Listedeki tüm elemanların sayı türünde olup olmadığını kontrol edin. Değilse makul bir geri bildirim verin.
4. °C cinsinden sıcaklık şu formül kullanılarak °F'ye dönüştürülebilir: `°F = (°C x 9/5) + 32`. °C'yi °F'ye dönüştüren _convert_celsius_to-fahrenheit_ (`convert_celsius_to_fahrenheit`) fonksiyonunu yazın.
5. Bir ay parametresi alan ve mevsimi (`Autumn`, `Winter`, `Spring` veya `Summer`) döndüren `check-season` (`check_season`) adında bir fonksiyon yazın.
6. Doğrusal bir denklemin eğimini döndüren `calculate_slope` adında bir fonksiyon yazın.
7. İkinci dereceden denklem şu şekilde hesaplanır: `ax² + bx + c = 0`. İkinci dereceden bir denklemin çözüm kümesini hesaplayan _solve_quadratic_eqn_ fonksiyonunu yazın.
8. `print_list` adında bir fonksiyon bildirin. Parametre olarak bir liste alsın ve listenin her bir elemanını yazdırsın.
9. `reverse_list` adında bir fonksiyon bildirin. Parametre olarak bir dizi (liste) alsın ve dizinin tersini döndürsün (döngü kullanın).

```py
print(reverse_list([1, 2, 3, 4, 5]))
# [5, 4, 3, 2, 1]
print(reverse_list(["A", "B", "C"])) 
# ["C", "B", "A"]
```

10. `capitalize_list_items` adında bir fonksiyon bildirin. Parametre olarak bir liste alsın ve elemanlarının baş harfleri büyütülmüş bir liste döndürsün.
11. `add_item` adında bir fonksiyon bildirin. Bir liste ve bir eleman parametresi alsın. Elemanın sona eklendiği listeyi döndürsün.

```py
food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk'];
print(add_item(food_stuff, 'Meat'))     # ['Potato', 'Tomato', 'Mango', 'Milk','Meat'];
numbers = [2, 3, 7, 9];
print(add_item(numbers, 5))      # [2, 3, 7, 9, 5]
```

12. `remove_item` adında bir fonksiyon bildirin. Bir liste ve bir eleman parametresi alsın. Elemanın çıkarıldığı listeyi döndürsün.

```py
food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(remove_item(food_stuff, 'Mango'))  # ['Potato', 'Tomato', 'Milk'];
numbers = [2, 3, 7, 9]
print(remove_item(numbers, 3))  # [2, 7, 9]
```

13. `sum_of_numbers` adında bir fonksiyon bildirin. Bir sayı parametresi alsın ve o aralıktaki tüm sayıları toplasın.

```py
print(sum_of_numbers(5))  # 15
print(sum_of_numbers(10)) # 55
print(sum_of_numbers(100)) # 5050
```

14. `sum_of_odds` adında bir fonksiyon bildirin. Bir sayı parametresi alsın ve o aralıktaki tüm tek sayıları toplasın.
15. `sum_of_even` adında bir fonksiyon bildirin. Bir sayı parametresi alsın ve o aralıktaki tüm çift sayıları toplasın.

### Alıştırmalar: Seviye 2

1. `evens_and_odds` adında bir fonksiyon bildirin. Parametre olarak pozitif bir tam sayı alsın ve sayıya kadar olan çift ve tek sayıların adedini saysın.

```py
    print(evens_and_odds(100))
    # The number of odds are 50.
    # The number of evens are 51.
```

2. Fonksiyonunuza `factorial` adını verin; parametre olarak bir tam sayı alsın ve sayının faktöriyelini döndürsün.
3. Fonksiyonunuza _is_empty_ adını verin; bir parametre alsın ve boş olup olmadığını kontrol etsin.
4. Liste alan farklı fonksiyonlar yazın. Bunlar sırasıyla ortalama (`calculate_mean`), ortanca (`calculate_median`), tepe değer (`calculate_mode`), açıklık (`calculate_range`), varyans (`calculate_variance`) ve standart sapma (`calculate_std`) hesaplamalıdır.
5. Varsayılan bir _name_ argümanı alan _greet_ adında bir fonksiyon yazın. Argüman verilmezse `"Hello, Guest!"` yazdırmalı, aksi takdirde kişiyi adıyla selamlamalıdır.

```py
    greet()
    # "Hello, Guest!
    greet("Alice")
    # "Hello, Alice!"
```

6. Belirsiz sayıda isimlendirilmiş argüman alan ve bunların adlarını ve değerlerini yazdıran _show_args_ adında bir fonksiyon oluşturun.

   ```py
   show_args(name="Alice", age=30, city="New York")
   # Received: name: Alice, age: 30, city: New York
   show_args(name="Bob", pet="Fluffy, the bunny")
   # Received: name: Bob, pet: Fluffy, the bunny
   ```

### Alıştırmalar: Seviye 3

1. Bir sayının asal olup olmadığını kontrol eden `is_prime` adında bir fonksiyon yazın.
2. Listedeki tüm elemanların benzersiz (unique) olup olmadığını kontrol eden bir fonksiyon yazın.
3. Listedeki tüm elemanların aynı veri türünde olup olmadığını kontrol eden bir fonksiyon yazın.
4. Verilen değişkenin geçerli bir Python değişkeni olup olmadığını kontrol eden bir fonksiyon yazın.
5. `data` klasörüne gidin ve `countries-data.py` dosyasına erişin.

- Dünyada en çok konuşulan dilleri bulan `most_spoken_languages` adında bir fonksiyon oluşturun. Dünyada en çok konuşulan 10 veya 20 dili azalan sırayla döndürmelidir.
- En kalabalık ülkeleri bulan `most_populated_countries` adında bir fonksiyon oluşturun. En kalabalık 10 veya 20 ülkeyi azalan sırayla döndürmelidir.

🎉 TEBRİKLER! 🎉

[<< 10. Gün](../10_Day_Loops/10_loops.md) | [12. Gün >>](../12_Day_Modules/12_modules.md)
