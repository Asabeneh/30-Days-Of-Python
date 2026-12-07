<div align="center">
  <h1> 30 Günde Python: 9. Gün - Koşullu İfadeler (Conditionals)</h1>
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

[<< 8. Gün](../08_Day_Dictionaries/08_dictionaries.md) | [10. Gün >>](../10_Day_Loops/10_loops.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 9. Gün](#-9-gün)
  - [Koşullu İfadeler (Conditionals)](#koşullu-i̇fadeler-conditionals)
    - [If Koşulu](#if-koşulu)
    - [If Else](#if-else)
    - [If Elif Else](#if-elif-else)
    - [Kısa Yazım (Short Hand)](#kısa-yazım-short-hand)
    - [İç İçe Koşullar (Nested Conditions)](#i̇ç-i̇çe-koşullar-nested-conditions)
    - [If Koşulu ve Mantıksal Operatörler](#if-koşulu-ve-mantıksal-operatörler)
    - [If ve Or Mantıksal Operatörleri](#if-ve-or-mantıksal-operatörleri)
  - [💻 Alıştırmalar: 9. Gün](#-alıştırmalar-9-gün)
    - [Alıştırmalar: Seviye 1](#alıştırmalar-seviye-1)
    - [Alıştırmalar: Seviye 2](#alıştırmalar-seviye-2)
    - [Alıştırmalar: Seviye 3](#alıştırmalar-seviye-3)

# 📘 9. Gün

## Koşullu İfadeler (Conditionals)

Varsayılan olarak bir Python betiğindeki ifadeler yukarıdan aşağıya doğru sıralı bir şekilde çalıştırılır. İşlem mantığı gerektiriyorsa, bu sıralı yürütme akışı iki şekilde değiştirilebilir:

- **Koşullu yürütme (Conditional execution):** Belirli bir ifade doğru (`True`) olduğunda bir veya daha fazla ifadeden oluşan bir kod bloğu çalıştırılır.
- **Tekrarlı yürütme (Repetitive execution):** Belirli bir ifade doğru olduğu sürece bir veya daha fazla ifadeden oluşan bir kod bloğu tekrar tekrar çalıştırılır. Bu bölümde `if`, `else` ve `elif` ifadelerini ele alacağız. Önceki bölümlerde öğrendiğimiz karşılaştırma ve mantıksal operatörler burada işimize yarayacaktır.

### If Koşulu

Python'da ve diğer programlama dillerinde `if` anahtar kelimesi, bir koşulun doğru olup olmadığını kontrol etmek ve doğruysa ilgili kod bloğunu çalıştırmak için kullanılır. İki nokta üst üste (`:`) işaretinden sonraki girintilemeye (indentation) dikkat edin.

```py
# söz dizimi
if condition:
    # koşul doğru olduğunda kodun bu kısmı çalışır
```

**Örnek: 1**

```py
a = 3
if a > 0:
    print('A is a positive number')
# A is a positive number
```

Yukarıdaki örnekte gördüğünüz gibi `3`, `0`'dan büyüktür. Koşul doğru olduğu için kod bloğu çalıştırılmıştır. Ancak koşul yanlış (`False`) olsaydı ekranda bir sonuç göremezdik. Koşulun yanlış olduğu durumun sonucunu görebilmek için `else` bloğuna sahip olmamız gerekir.

### If Else

Koşul doğruysa ilk blok çalıştırılır, doğru değilse `else` bloğu çalışır.

```py
# söz dizimi
if condition:
    # koşul doğru olduğunda kodun bu kısmı çalışır
else:
    # koşul yanlış olduğunda kodun bu kısmı çalışır
```

**Örnek:**

```py
a = 3
if a < 0:
    print('A is a negative number')
else:
    print('A is a positive number')
```

Yukarıdaki koşul yanlış çıktığı için `else` bloğu çalıştırılmıştır. Peki kontrol edeceğimiz durum ikiden fazlaysa ne yaparız? `elif` kullanabiliriz.

### If Elif Else

Günlük hayatımızda her gün kararlar veririz. Kararlarımızı sadece bir veya iki koşulu değil, birden fazla koşulu kontrol ederek veririz. Tıpkı hayattaki gibi programlama da koşullarla doludur. Birden fazla koşulumuz olduğunda `elif` kullanırız.

```py
# söz dizimi
if condition:
    code
elif condition:
    code
else:
    code
```

**Örnek:**

```py
a = 0
if a > 0:
    print('A is a positive number')
elif a < 0:
    print('A is a negative number')
else:
    print('A is zero')
```

### Kısa Yazım (Short Hand)

```py
# söz dizimi
code if condition else code
```

**Örnek:**

```py
a = 3
print('A is positive') if a > 0 else print('A is negative') # ilk koşul sağlandı, 'A is positive' yazdırılır
```

### İç İçe Koşullar (Nested Conditions)

Koşullar iç içe yazılabilir:

```py
# söz dizimi
if condition:
    code
    if condition:
        code
```

**Örnek:**

```py
a = 0
if a > 0:
    if a % 2 == 0:
        print('A is a positive and even integer')
    else:
        print('A is a positive number')
elif a == 0:
    print('A is zero')
else:
    print('A is a negative number')
```

Mantıksal `and` operatörünü kullanarak iç içe koşul yazmaktan kaçınabiliriz.

### If Koşulu ve Mantıksal Operatörler

```py
# söz dizimi
if condition and condition:
    code
```

**Örnek:**

```py
a = 0
if a > 0 and a % 2 == 0:
        print('A is an even and positive integer')
elif a > 0 and a % 2 !=  0:
     print('A is a positive integer')
elif a == 0:
    print('A is zero')
else:
    print('A is negative')
```

### If ve Or Mantıksal Operatörleri

```py
# söz dizimi
if condition or condition:
    code
```

**Örnek:**

```py
user = 'James'
access_level = 3
if user == 'admin' or access_level >= 4:
        print('Access granted!')
else:
    print('Access denied!')
```

🌕 Harika gidiyorsun. Asla pes etme çünkü büyük şeyler zaman alır. 9. gün görevlerini tamamladın ve mükemmelliğe giden yolda 9 adım öne geçtin. Şimdi zihnin ve pratik becerilerin için biraz alıştırma yapma zamanı.

## 💻 Alıştırmalar: 9. Gün

### Alıştırmalar: Seviye 1

1. `input("Enter your age: ")` kullanarak kullanıcıdan yaş bilgisini alın. Kullanıcı 18 yaşında veya daha büyükse `"You are old enough to drive."` geri bildirimini verin. 18'in altındaysa eksik kalan yıl sayısını bekleyeceğini belirten bir geri bildirim verin. Örnek çıktı:

    ```sh
    Enter your age: 30
    You are old enough to learn to drive.
    Çıktı:
    Enter your age: 15
    You need 3 more years to learn to drive.
    ```

2. `if ... else` kullanarak `my_age` ve `your_age` değerlerini karşılaştırın. Kim daha büyük (ben mi sen mi)? Yaşı girdi olarak almak için `input("Enter your age: ")` kullanın. 1 yıllık yaş farkı için `'year'`, daha büyük farklar için `'years'` ve `my_age = your_age` durumu için özel bir metin yazdırmak üzere iç içe koşul (`nested condition`) kullanabilirsiniz. Örnek çıktı:

    ```sh
    Enter your age: 30
    You are 5 years older than me.
    ```

3. Kullanıcıdan `input` istemi kullanarak iki sayı alın. `a`, `b`'den büyükse `"a is greater than b"`, `a`, `b`'den küçükse `"a is smaller than b"`, aksi halde `"a is equal to b"` çıktısını döndürün. Örnek çıktı:

```sh
Enter number one: 4
Enter number two: 3
4 is greater than 3
```

### Alıştırmalar: Seviye 2

1. Öğrencilere puanlarına göre harf notu veren bir kod yazın:

    ```sh
    90-100, A
    80-89, B
    70-79, C
    60-69, D
    0-59, F
    ```

2. Kullanıcıdan ay adını alın, ardından mevsimin Sonbahar (`Autumn`), Kış (`Winter`), İlkbahar (`Spring`) veya Yaz (`Summer`) olup olmadığını kontrol edin. Kullanıcı girdisi:
   - Eylül (`September`), Ekim (`October`) veya Kasım (`November`) ise mevsim Sonbahardır (`Autumn`).
   - Aralık (`December`), Ocak (`January`) veya Şubat (`February`) ise mevsim Kıştır (`Winter`).
   - Mart (`March`), Nisan (`April`) veya Mayıs (`May`) ise mevsim İlkbahardır (`Spring`).
   - Haziran (`June`), Temmuz (`July`) veya Ağustos (`August`) ise mevsim Yazdır (`Summer`).

3. Aşağıdaki liste bazı meyveleri içermektedir:

    ```sh
    fruits = ['banana', 'orange', 'mango', 'lemon']
    ```

    Bir meyve listede yoksa meyveyi listeye ekleyin ve güncellenmiş listeyi yazdırın. Meyve listede zaten varsa `print('That fruit already exist in the list')` yazdırın.

### Alıştırmalar: Seviye 3

1. Burada bir `person` sözlüğü verilmiştir. Dilediğiniz gibi düzenleyebilirsiniz!

```py
person={
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}
```

* `person` sözlüğünde `skills` anahtarının olup olmadığını kontrol edin; varsa `skills` listesindeki ortanca beceriyi yazdırın.
* `person` sözlüğünde `skills` anahtarının olup olmadığını kontrol edin; varsa kişinin `'Python'` becerisine sahip olup olmadığını kontrol edip sonucu yazdırın.
* Kişinin becerileri yalnızca `JavaScript` ve `React` içeriyorsa `print('He is a front end developer')`; becerileri `Node`, `Python`, `MongoDB` içeriyorsa `print('He is a backend developer')`; becerileri `React`, `Node` ve `MongoDB` içeriyorsa `print('He is a fullstack developer')`; aksi halde `print('unknown title')` yazdırın — daha doğru sonuçlar için daha fazla koşul iç içe eklenebilir!
* Kişi evliyse (`is_married`) ve Finlandiya'da (`Finland`) yaşıyorsa bilgileri aşağıdaki biçimde yazdırın:

```py
Asabeneh Yetayeh lives in Finland. He is married.
```

🎉 TEBRİKLER! 🎉

[<< 8. Gün](../08_Day_Dictionaries/08_dictionaries.md) | [10. Gün >>](../10_Day_Loops/10_loops.md)
