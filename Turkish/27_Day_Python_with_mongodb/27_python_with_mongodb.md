<div align="center">
  <h1> 30 Günde Python: 27. Gün - Python ve MongoDB</h1>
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

[<< 26. Gün](../26_Day_Python_web/26_python_web.md) | [28. Gün >>](../28_Day_API/28_API.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 27. Gün](#-27-gün)
- [Python ve MongoDB](#python-ve-mongodb)
  - [MongoDB](#mongodb)
    - [SQL ve NoSQL Karşılaştırması](#sql-ve-nosql-karşılaştırması)
    - [Bağlantı Dizisi Alma (MongoDB URI)](#bağlantı-dizisi-alma-mongodb-uri)
    - [Flask Uygulamasını MongoDB Kümesine Bağlama](#flask-uygulamasını-mongodb-kümesine-bağlama)
    - [Veritabanı ve Koleksiyon Oluşturma](#veritabanı-ve-koleksiyon-oluşturma)
    - [Koleksiyona Birden Fazla Belge Ekleme](#koleksiyona-birden-fazla-belge-ekleme)
    - [MongoDB Find (Veri Bulma)](#mongodb-find-veri-bulma)
    - [Sorgu ile Arama (Find with Query)](#sorgu-ile-arama-find-with-query)
    - [Değiştirici (Modifier) ile Sorgulama](#değiştirici-modifier-ile-sorgulama)
    - [Belgeleri Sınırlandırma (Limit)](#belgeleri-sınırlandırma-limit)
    - [Sıralamalı Arama (Sort)](#sıralamalı-arama-sort)
    - [Sorgu ile Güncelleme](#sorgu-ile-güncelleme)
    - [Belge Silme](#belge-silme)
    - [Koleksiyonu Kaldırma (Drop)](#koleksiyonu-kaldırma-drop)
  - [💻 Alıştırmalar: 27. Gün](#-alıştırmalar-27-gün)

# 📘 27. Gün

# Python ve MongoDB

Python güçlü bir arka uç (backend) teknolojisidir ve farklı veritabanı uygulamalarıyla bağlanabilir. Hem SQL hem de NoSQL veritabanlarına bağlanabilir. Bu bölümde Python'u bir NoSQL veritabanı olan MongoDB veritabanına bağlayacağız.

## MongoDB

MongoDB bir NoSQL veritabanıdır. MongoDB verileri JSON benzeri belgeler (documents) halinde saklar; bu da MongoDB'yi son derece esnek ve ölçeklenebilir kılar. SQL ve NoSQL veritabanlarının farklı terminolojilerine göz atalım. Aşağıdaki görsel SQL ve NoSQL veritabanları arasındaki farkı açıkça ortaya koymaktadır.

### SQL ve NoSQL Karşılaştırması

![SQL ve NoSQL Karşılaştırması](../../images/mongoDB/sql-vs-nosql.png)

Bu bölümde bir NoSQL veritabanı olan MongoDB'ye odaklanacağız. [MongoDB](https://www.mongodb.com/) web sitesine gidip "Sign In" butonuna ve ardından bir sonraki sayfada "Register" bağlantısına tıklayarak kayıt olalım.

![MongoDB Kayıt Sayfaları](../../images/mongoDB/mongodb-signup-page.png)

Alanları doldurun ve devam et (continue) butonuna tıklayın:

![MongoDB Kayıt](../../images/mongoDB/mongodb-register.png)

Ücretsiz planı (free plan) seçin:

![MongoDB Ücretsiz Plan](../../images/mongoDB/mongodb-free.png)

Size en yakın ücretsiz bölgeyi seçin ve kümeniz (cluster) için herhangi bir ad verin:

![MongoDB Küme Adı](../../images/mongoDB/mongodb-cluster-name.png)

Artık ücretsiz bir sanal çalışma alanı (sandbox) oluşturuldu:

![MongoDB Sandbox](../../images/mongoDB/mongodb-sandbox.png)

Tüm yerel (localhost) IP erişimlerine izin verin:

![MongoDB IP Erişimine İzin Verme](../../images/mongoDB/mongodb-allow-ip-access.png)

Kullanıcı adı ve parola ekleyin:

![MongoDB Kullanıcı Ekleme](../../images/mongoDB/mongodb-add-user.png)

Bir MongoDB URI bağlantısı oluşturun:

![MongoDB URI Oluşturma](../../images/mongoDB/mongodb-create-uri.png)

Python 3.6 veya üzeri sürücüyü (driver) seçin:

![MongoDB Python Sürücüsü](../../images/mongoDB/mongodb-python-driver.png)

### Bağlantı Dizisi Alma (MongoDB URI)

Bağlantı dizisi (connection string) adresini kopyaladığınızda şuna benzer bir metin elde edeceksiniz:

```sh
mongodb+srv://asabeneh:<password>@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority
```

URL'nin karmaşık görünmesinden endişe etmeyin; bu yalnızca uygulamanızı MongoDB'ye bağlamanın bir yoludur.
`<password>` yer tutucusunu, kullanıcı eklerken belirlediğiniz parolayla değiştirelim.

**Örnek:**

```sh
mongodb+srv://asabeneh:123123123@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority
```

Şimdi gerekli yerleri değiştirdim; parola `123123` (veya `123123123`) ve veritabanının adı *thirty_days_python* olarak düşünülebilir. Bu yalnızca bir örnektir; gerçek parolanız örnekteki paroladan çok daha güçlü olmalıdır.

Python'un MongoDB veritabanına erişebilmesi için bir MongoDB sürücüsüne ihtiyacı vardır. Uygulamamızı MongoDB veritabanına bağlamak için _pymongo_ ile birlikte _dnspython_ paketini kullanacağız. Proje dizininizin içinde `pymongo` ve `dnspython` paketlerini kurun.

```sh
pip install pymongo dnspython
```

`mongodb+srv://` URI adreslerini kullanabilmek için `"dnspython"` modülünün kurulu olması gerekir. `dnspython`, Python için geliştirilmiş bir DNS araç takımıdır ve neredeyse tüm kayıt türlerini destekler.

### Flask Uygulamasını MongoDB Kümesine Bağlama

```py
# flask'ı içe aktaralım
from flask import Flask, render_template
import os # işletim sistemi modülünü içe aktarma
MONGODB_URI = 'mongodb+srv://asabeneh:your_password_goes_here@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
print(client.list_database_names())

app = Flask(__name__)
if __name__ == '__main__':
    # yayına alma (deployment) için environ kullanıyoruz
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)

```

Yukarıdaki kodu çalıştırdığımızda varsayılan MongoDB veritabanlarını alırız:

```sh
['admin', 'local']
```

### Veritabanı ve Koleksiyon Oluşturma

Bir veritabanı oluşturalım; MongoDB'de veritabanı ve koleksiyon henüz mevcut değilse ilk veri eklendiğinde otomatik olarak oluşturulur. *thirty_days_of_python* adında bir veritabanı ve *students* adında bir koleksiyon oluşturalım.

Veritabanı oluşturmak için:

```sh
db = client.name_of_databse # bir veritabanını bu şekilde veya ikinci yöntemle oluşturabiliriz
db = client['name_of_database']
```

```py
# flask'ı içe aktaralım
from flask import Flask, render_template
import os # işletim sistemi modülünü içe aktarma
MONGODB_URI = 'mongodb+srv://asabeneh:your_password_goes_here@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
# Veritabanı oluşturma
db = client.thirty_days_of_python
# students koleksiyonunu oluşturma ve bir belge ekleme
db.students.insert_one({'name': 'Asabeneh', 'country': 'Finland', 'city': 'Helsinki', 'age': 250})
print(client.list_database_names())

app = Flask(__name__)
if __name__ == '__main__':
    # yayına alma (deployment) için environ kullanıyoruz
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

Bir veritabanı tanımladıktan sonra `students` koleksiyonunu da oluşturduk ve bir belge (document) eklemek için *insert_one()* metodunu kullandık.
Artık *thirty_days_of_python* veritabanı ve *students* koleksiyonu oluşturulmuş, belge de içine eklenmiştir.
MongoDB kümenizi kontrol ettiğinizde hem veritabanını hem de koleksiyonu göreceksiniz. Koleksiyonun içinde eklediğimiz belge yer alacaktır.

```sh
['thirty_days_of_python', 'admin', 'local']
```

MongoDB kümesinde bunu görüyorsanız veritabanını ve koleksiyonu başarıyla oluşturmuşsunuz demektir.

![Veritabanı ve Koleksiyon Oluşturma](../../images/mongoDB/mongodb-creating_database.png)

Görselde dikkat ettiyseniz belge, birincil anahtar (primary key) görevi gören uzun bir kimlik (`_id`) ile oluşturulmuştur. Her belge oluşturduğumuzda MongoDB onun için benzersiz bir kimlik üretir.

### Koleksiyona Birden Fazla Belge Ekleme

*insert_one()* metodu tek seferde bir öğe ekler; tek seferde birden fazla belge eklemek istiyorsak ya *insert_many()* metodunu ya da bir `for` döngüsünü kullanırız.
Birden fazla belgeyi tek seferde eklemek için `for` döngüsü kullanabiliriz:

```py
# flask'ı içe aktaralım
from flask import Flask, render_template
import os # işletim sistemi modülünü içe aktarma
MONGODB_URI = 'mongodb+srv://asabeneh:your_password_goes_here@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)

students = [
        {'name':'David','country':'UK','city':'London','age':34},
        {'name':'John','country':'Sweden','city':'Stockholm','age':28},
        {'name':'Sami','country':'Finland','city':'Helsinki','age':25},
    ]
for student in students:
    db.students.insert_one(student)


app = Flask(__name__)
if __name__ == '__main__':
    # yayına alma (deployment) için environ kullanıyoruz
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

### MongoDB Find (Veri Bulma)

*find()* ve *find_one()* (JavaScript tarafında *findOne()*) metotları, MongoDB veritabanındaki bir koleksiyonda veri bulmak için kullanılan yaygın metotlardır. MySQL veritabanındaki `SELECT` ifadesine benzer.
Bir veritabanı koleksiyonundan tek bir belge almak için _find_one()_ metodunu kullanalım.

- *find_one({"\_id": ObjectId("id")})*: Bir kimlik (id) belirtilmezse ilk kaydı getirir.

```py
# flask'ı içe aktaralım
from flask import Flask, render_template
import os # işletim sistemi modülünü içe aktarma
MONGODB_URI = 'mongodb+srv://asabeneh:your_password_goes_here@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme
student = db.students.find_one()
print(student)


app = Flask(__name__)
if __name__ == '__main__':
    # yayına alma (deployment) için environ kullanıyoruz
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)

```

```sh
{'_id': ObjectId('5df68a21f106fe2d315bbc8b'), 'name': 'Asabeneh', 'country': 'Helsinki', 'city': 'Helsinki', 'age': 250}
```

Yukarıdaki sorgu ilk kaydı döndürür ancak belirli bir `_id` kullanarak doğrudan belirli bir belgeyi hedefleyebiliriz. Bir örnek yapalım; David nesnesini getirmek için David'in kimliğini kullanalım:
`'_id':ObjectId('5df68a23f106fe2d315bbc8c')`

```py
# flask'ı içe aktaralım
from flask import Flask, render_template
import os # işletim sistemi modülünü içe aktarma
from bson.objectid import ObjectId # id nesnesi
MONGODB_URI = 'mongodb+srv://asabeneh:your_password_goes_here@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme
student = db.students.find_one({'_id':ObjectId('5df68a23f106fe2d315bbc8c')})
print(student)

app = Flask(__name__)
if __name__ == '__main__':
    # yayına alma (deployment) için environ kullanıyoruz
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

```sh
{'_id': ObjectId('5df68a23f106fe2d315bbc8c'), 'name': 'David', 'country': 'UK', 'city': 'London', 'age': 34}
```

Yukarıdaki örneklerle _find_one()_ metodunun nasıl kullanıldığını gördük. Şimdi _find()_ metoduna geçelim.

- _find()_: Bir sorgu nesnesi vermezsek koleksiyondaki tüm kayıtları döndürür. Dönen nesne bir `pymongo.cursor` nesnesidir.

```py
# flask'ı içe aktaralım
from flask import Flask, render_template
import os # işletim sistemi modülünü içe aktarma

MONGODB_URI = 'mongodb+srv://asabeneh:your_password_goes_here@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme
students = db.students.find()
for student in students:
    print(student)

app = Flask(__name__)
if __name__ == '__main__':
    # yayına alma (deployment) için environ kullanıyoruz
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

```sh
{'_id': ObjectId('5df68a21f106fe2d315bbc8b'), 'name': 'Asabeneh', 'country': 'Finland', 'city': 'Helsinki', 'age': 250}
{'_id': ObjectId('5df68a23f106fe2d315bbc8c'), 'name': 'David', 'country': 'UK', 'city': 'London', 'age': 34}
{'_id': ObjectId('5df68a23f106fe2d315bbc8d'), 'name': 'John', 'country': 'Sweden', 'city': 'Stockholm', 'age': 28}
{'_id': ObjectId('5df68a23f106fe2d315bbc8e'), 'name': 'Sami', 'country': 'Finland', 'city': 'Helsinki', 'age': 25}
```

_find({}, {})_ metoduna ikinci bir nesne geçirerek hangi alanların döndürüleceğini belirtebiliriz. `0` dahil etme, `1` ise dahil et anlamına gelir; ancak `_id` alanı dışında aynı sorguda `0` ve `1` değerlerini bir arada karıştıramayız.

```py
# flask'ı içe aktaralım
from flask import Flask, render_template
import os # işletim sistemi modülünü içe aktarma

MONGODB_URI = 'mongodb+srv://asabeneh:your_password_goes_here@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme
students = db.students.find({}, {"_id":0,  "name": 1, "country":1}) # 0 dahil etme, 1 ise dahil et anlamına gelir
for student in students:
    print(student)

app = Flask(__name__)
if __name__ == '__main__':
    # yayına alma (deployment) için environ kullanıyoruz
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

```sh
{'name': 'Asabeneh', 'country': 'Finland'}
{'name': 'David', 'country': 'UK'}
{'name': 'John', 'country': 'Sweden'}
{'name': 'Sami', 'country': 'Finland'}
```

### Sorgu ile Arama (Find with Query)

MongoDB'de `find` metodu bir sorgu nesnesi alabilir. Bir sorgu nesnesi geçirerek istediğimiz belgeleri filtreleyebiliriz.

```py
# flask'ı içe aktaralım
from flask import Flask, render_template
import os # işletim sistemi modülünü içe aktarma

MONGODB_URI = 'mongodb+srv://asabeneh:your_password_goes_here@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme

query = {
    "country":"Finland"
}
students = db.students.find(query)

for student in students:
    print(student)


app = Flask(__name__)
if __name__ == '__main__':
    # yayına alma (deployment) için environ kullanıyoruz
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

```sh
{'_id': ObjectId('5df68a21f106fe2d315bbc8b'), 'name': 'Asabeneh', 'country': 'Finland', 'city': 'Helsinki', 'age': 250}
{'_id': ObjectId('5df68a23f106fe2d315bbc8e'), 'name': 'Sami', 'country': 'Finland', 'city': 'Helsinki', 'age': 25}
```

Değiştiricilerle (modifiers) sorgu:

```py
# flask'ı içe aktaralım
from flask import Flask, render_template
import os # işletim sistemi modülünü içe aktarma
import pymongo

MONGODB_URI = 'mongodb+srv://asabeneh:your_password_goes_here@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme

query = {
    "city":"Helsinki"
}
students = db.students.find(query)
for student in students:
    print(student)


app = Flask(__name__)
if __name__ == '__main__':
    # yayına alma (deployment) için environ kullanıyoruz
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

```sh
{'_id': ObjectId('5df68a21f106fe2d315bbc8b'), 'name': 'Asabeneh', 'country': 'Finland', 'city': 'Helsinki', 'age': 250}
{'_id': ObjectId('5df68a23f106fe2d315bbc8e'), 'name': 'Sami', 'country': 'Finland', 'city': 'Helsinki', 'age': 25}
```

### Değiştirici (Modifier) ile Sorgulama

```py
# flask'ı içe aktaralım
from flask import Flask, render_template
import os # işletim sistemi modülünü içe aktarma
import pymongo

MONGODB_URI = 'mongodb+srv://asabeneh:your_password_goes_here@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme
query = {
    "country":"Finland",
    "city":"Helsinki"
}
students = db.students.find(query)
for student in students:
    print(student)


app = Flask(__name__)
if __name__ == '__main__':
    # yayına alma (deployment) için environ kullanıyoruz
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

```sh
{'_id': ObjectId('5df68a21f106fe2d315bbc8b'), 'name': 'Asabeneh', 'country': 'Finland', 'city': 'Helsinki', 'age': 250}
{'_id': ObjectId('5df68a23f106fe2d315bbc8e'), 'name': 'Sami', 'country': 'Finland', 'city': 'Helsinki', 'age': 25}
```

Değiştiricilerle (modifiers) sorgu:

```py
# flask'ı içe aktaralım
from flask import Flask, render_template
import os # işletim sistemi modülünü içe aktarma
import pymongo

MONGODB_URI = 'mongodb+srv://asabeneh:your_password_goes_here@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme
query = {"age":{"$gt":30}}
students = db.students.find(query)
for student in students:
    print(student)

app = Flask(__name__)
if __name__ == '__main__':
    # yayına alma (deployment) için environ kullanıyoruz
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

```sh
{'_id': ObjectId('5df68a21f106fe2d315bbc8b'), 'name': 'Asabeneh', 'country': 'Finland', 'city': 'Helsinki', 'age': 250}
{'_id': ObjectId('5df68a23f106fe2d315bbc8c'), 'name': 'David', 'country': 'UK', 'city': 'London', 'age': 34}
```

```py
# flask'ı içe aktaralım
from flask import Flask, render_template
import os # işletim sistemi modülünü içe aktarma
import pymongo

MONGODB_URI = 'mongodb+srv://asabeneh:your_password_goes_here@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme
query = {"age":{"$gt":30}}
students = db.students.find(query)
for student in students:
    print(student)
```

```sh
{'_id': ObjectId('5df68a23f106fe2d315bbc8d'), 'name': 'John', 'country': 'Sweden', 'city': 'Stockholm', 'age': 28}
{'_id': ObjectId('5df68a23f106fe2d315bbc8e'), 'name': 'Sami', 'country': 'Finland', 'city': 'Helsinki', 'age': 25}
```

### Belgeleri Sınırlandırma (Limit)

_limit()_ metodunu kullanarak döndüreceğimiz belge sayısını sınırlandırabiliriz.

```py
# flask'ı içe aktaralım
from flask import Flask, render_template
import os # işletim sistemi modülünü içe aktarma
import pymongo

MONGODB_URI = 'mongodb+srv://asabeneh:your_password_goes_here@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme
db.students.find().limit(3)
```

### Sıralamalı Arama (Sort)

Varsayılan olarak sıralama (`sort`) artan düzendedir (ascending). `-1` parametresini ekleyerek sıralamayı azalan düzene (descending) çevirebiliriz.

```py
# flask'ı içe aktaralım
from flask import Flask, render_template
import os # işletim sistemi modülünü içe aktarma
import pymongo

MONGODB_URI = 'mongodb+srv://asabeneh:your_password_goes_here@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme
students = db.students.find().sort('name')
for student in students:
    print(student)


students = db.students.find().sort('name',-1)
for student in students:
    print(student)

students = db.students.find().sort('age')
for student in students:
    print(student)

students = db.students.find().sort('age',-1)
for student in students:
    print(student)

app = Flask(__name__)
if __name__ == '__main__':
    # yayına alma (deployment) için environ kullanıyoruz
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

Artan düzen (Ascending order):

```sh
{'_id': ObjectId('5df68a21f106fe2d315bbc8b'), 'name': 'Asabeneh', 'country': 'Finland', 'city': 'Helsinki', 'age': 250}
{'_id': ObjectId('5df68a23f106fe2d315bbc8c'), 'name': 'David', 'country': 'UK', 'city': 'London', 'age': 34}
{'_id': ObjectId('5df68a23f106fe2d315bbc8d'), 'name': 'John', 'country': 'Sweden', 'city': 'Stockholm', 'age': 28}
{'_id': ObjectId('5df68a23f106fe2d315bbc8e'), 'name': 'Sami', 'country': 'Finland', 'city': 'Helsinki', 'age': 25}
```

Azalan düzen (Descending order):

```sh
{'_id': ObjectId('5df68a23f106fe2d315bbc8e'), 'name': 'Sami', 'country': 'Finland', 'city': 'Helsinki', 'age': 25}
{'_id': ObjectId('5df68a23f106fe2d315bbc8d'), 'name': 'John', 'country': 'Sweden', 'city': 'Stockholm', 'age': 28}
{'_id': ObjectId('5df68a23f106fe2d315bbc8c'), 'name': 'David', 'country': 'UK', 'city': 'London', 'age': 34}
{'_id': ObjectId('5df68a21f106fe2d315bbc8b'), 'name': 'Asabeneh', 'country': 'Finland', 'city': 'Helsinki', 'age': 250}
```

### Sorgu ile Güncelleme

Tek bir öğeyi güncellemek için *update_one()* metodunu kullanacağız. Bu metot biri sorgu, diğeri yeni değer nesnesi olmak üzere iki nesne alır.
İlk kişi olan Asabeneh'e pek gerçekçi olmayan bir yaş girilmiş. Asabeneh'in yaşını güncelleyelim:

```py
# flask'ı içe aktaralım
from flask import Flask, render_template
import os # işletim sistemi modülünü içe aktarma
import pymongo

MONGODB_URI = 'mongodb+srv://asabeneh:your_password_goes_here@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme

query = {'age':250}
new_value = {'$set':{'age':38}}

db.students.update_one(query, new_value)
# yaşın güncellenip güncellenmediğini görmek için sonucu kontrol edelim
for student in db.students.find():
    print(student)


app = Flask(__name__)
if __name__ == '__main__':
    # yayına alma (deployment) için environ kullanıyoruz
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

```sh
{'_id': ObjectId('5df68a21f106fe2d315bbc8b'), 'name': 'Asabeneh', 'country': 'Finland', 'city': 'Helsinki', 'age': 38}
{'_id': ObjectId('5df68a23f106fe2d315bbc8c'), 'name': 'David', 'country': 'UK', 'city': 'London', 'age': 34}
{'_id': ObjectId('5df68a23f106fe2d315bbc8d'), 'name': 'John', 'country': 'Sweden', 'city': 'Stockholm', 'age': 28}
{'_id': ObjectId('5df68a23f106fe2d315bbc8e'), 'name': 'Sami', 'country': 'Finland', 'city': 'Helsinki', 'age': 25}
```

Tek seferde birden fazla belgeyi güncellemek istediğimizde *update_many()* metodunu kullanırız.

### Belge Silme

*delete_one()* metodu bir belgeyi siler. *delete_one()* parametre olarak bir sorgu nesnesi alır ve yalnızca eşleşen ilk kaydı kaldırır.
Koleksiyondan John kaydını kaldıralım:

```py
# flask'ı içe aktaralım
from flask import Flask, render_template
import os # işletim sistemi modülünü içe aktarma
import pymongo

MONGODB_URI = 'mongodb+srv://asabeneh:your_password_goes_here@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme

query = {'name':'John'}
db.students.delete_one(query)

for student in db.students.find():
    print(student)
# kaydın silinip silinmediğini görmek için sonucu kontrol edelim
for student in db.students.find():
    print(student)


app = Flask(__name__)
if __name__ == '__main__':
    # yayına alma (deployment) için environ kullanıyoruz
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

```sh
{'_id': ObjectId('5df68a21f106fe2d315bbc8b'), 'name': 'Asabeneh', 'country': 'Finland', 'city': 'Helsinki', 'age': 38}
{'_id': ObjectId('5df68a23f106fe2d315bbc8c'), 'name': 'David', 'country': 'UK', 'city': 'London', 'age': 34}
{'_id': ObjectId('5df68a23f106fe2d315bbc8e'), 'name': 'Sami', 'country': 'Finland', 'city': 'Helsinki', 'age': 25}
```

Gördüğünüz gibi John koleksiyondan kaldırıldı.

Birden fazla belgeyi silmek istediğimizde *delete_many()* metodunu kullanırız; bu metot da bir sorgu nesnesi alır. Eğer *delete_many({})* metoduna boş bir sorgu nesnesi geçirirsek koleksiyondaki tüm belgeleri siler.

### Koleksiyonu Kaldırma (Drop)

_drop()_ metodunu kullanarak bir koleksiyonu veritabanından tamamen silebiliriz.

```py
# flask'ı içe aktaralım
from flask import Flask, render_template
import os # işletim sistemi modülünü içe aktarma
import pymongo

MONGODB_URI = 'mongodb+srv://asabeneh:your_password_goes_here@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme
db.students.drop()
```

Artık `students` koleksiyonunu veritabanından sildik.

## 💻 Alıştırmalar: 27. Gün

🎉 TEBRİKLER! 🎉

[<< 26. Gün](../26_Day_Python_web/26_python_web.md) | [28. Gün >>](../28_Day_API/28_API.md)
