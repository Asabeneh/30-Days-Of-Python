<div align="center">
  <h1> 30 Günde Python: 29. Gün - API Oluşturma</h1>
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

[<< 28. Gün](../28_Day_API/28_API.md) | [30. Gün >>](../30_Day_Conclusions/30_conclusions.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [29. Gün](#29-gün)
- [API Oluşturma](#api-oluşturma)
  - [Bir API'nin Yapısı](#bir-apinin-yapısı)
  - [GET Kullanarak Veri Çekme](#get-kullanarak-veri-çekme)
  - [Kimlik (ID) ile Belge Getirme](#kimlik-id-ile-belge-getirme)
  - [POST Kullanarak Veri Oluşturma](#post-kullanarak-veri-oluşturma)
  - [PUT Kullanarak Güncelleme](#put-kullanarak-güncelleme)
  - [DELETE Kullanarak Belge Silme](#delete-kullanarak-belge-silme)
- [💻 Alıştırmalar: 29. Gün](#-alıştırmalar-29-gün)

## 29. Gün

## API Oluşturma


Bu bölümde veriler üzerinde GET, PUT, POST ve DELETE işlemleri yapmak için HTTP istek metotlarını kullanan bir RESTful API'yi ele alacağız.

RESTful API, verileri okumak (GET), güncellemek (PUT), oluşturmak (POST) ve silmek (DELETE) için HTTP isteklerini kullanan bir uygulama programlama arayüzüdür (API). Önceki bölümlerde Python, Flask ve MongoDB hakkında bilgi edindik. Edindiğimiz bu bilgileri Python Flask ve MongoDB kullanarak bir RESTful API geliştirmek için kullanacağız. CRUD (Create - Oluşturma, Read - Okuma, Update - Güncelleme, Delete - Silme) işlemlerine sahip olan her uygulamanın veritabanında veri oluşturmak, veri almak, veriyi güncellemek veya veriyi silmek için bir API'si vardır.

Tarayıcı doğrudan yalnızca GET isteklerini işleyebilir. Bu nedenle tüm istek metotlarını (GET, POST, PUT, DELETE) test etmemize ve yönetmemize yardımcı olacak bir araca ihtiyacımız vardır.

API Örnekleri:

- Ülkeler API'si (Countries API): https://restcountries.eu/rest/v2/all
- Kedi ırkları API'si (Cats breed API): https://api.thecatapi.com/v1/breeds

[Postman](https://www.getpostman.com/), API geliştirme söz konusu olduğunda çok popüler bir araçtır. Bu bölümü uygulamalı olarak yapmak istiyorsanız [Postman'i indirmeniz](https://www.getpostman.com/) gerekir. Postman'e alternatif olarak [Insomnia](https://insomnia.rest/download) aracını da kullanabilirsiniz.

![Postman](../../images/postman.png)

### Bir API'nin Yapısı

Bir API uç noktası (endpoint), bir kaynağı getirmeye, oluşturmaya, güncellemeye veya silmeye yardımcı olan bir URL'dir. Yapısı şu şekildedir:
Örnek:
https://api.twitter.com/1.1/lists/members.json
Belirtilen listenin üyelerini döndürür. Özel (private) liste üyeleri yalnızca kimliği doğrulanmış kullanıcı belirtilen listenin sahibiyse gösterilir.
Şirket adını sürüm bilgisi, ardından da API'nin amacı takip eder.
Metotlar:
HTTP metotları ve URL'ler

API, nesne işlemleri için aşağıdaki HTTP metotlarını kullanır:

```sh
GET        Nesne getirme (okuma) için kullanılır
POST       Nesne oluşturma ve nesne eylemleri için kullanılır
PUT        Nesne güncelleme için kullanılır
DELETE     Nesne silme için kullanılır
```

30DaysOfPython öğrencileri hakkında bilgi toplayan bir API oluşturalım. Öğrencilerin ad (`name`), ülke (`country`), şehir (`city`), doğum yılı/tarihi (`birthyear`), yetenekler (`skills`) ve özgeçmiş (`bio`) bilgilerini toplayacağız.

Bu API'yi hayata geçirmek için şunları kullanacağız:

- Postman
- Python
- Flask
- MongoDB

### GET Kullanarak Veri Çekme

Bu adımda örnek (dummy) veriler kullanalım ve bunları JSON biçiminde döndürelim. Veriyi JSON olarak döndürmek için `json` modülünü ve Flask'ın `Response` sınıfını kullanacağız.

```py
# flask'ı içe aktaralım

from flask import Flask,  Response
import json
import os

app = Flask(__name__)

@app.route('/api/v1.0/students', methods = ['GET'])
def students ():
    student_list = [
        {
            'name':'Asabeneh',
            'country':'Finland',
            'city':'Helsinki',
            'skills':['HTML', 'CSS','JavaScript','Python']
        },
        {
            'name':'David',
            'country':'UK',
            'city':'London',
            'skills':['Python','MongoDB']
        },
        {
            'name':'John',
            'country':'Sweden',
            'city':'Stockholm',
            'skills':['Java','C#']
        }
    ]
    return Response(json.dumps(student_list), mimetype='application/json')


if __name__ == '__main__':
    # yayına alma (deployment) için
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

Tarayıcıda http://localhost:5000/api/v1.0/students URL'sine istek gönderdiğinizde şunu elde edersiniz:

![Tarayıcıda GET İsteği](../../images/get_on_browser.png)

Postman üzerinden http://localhost:5000/api/v1.0/students URL'sine istek gönderdiğinizde şunu elde edersiniz:

![Postman'de GET İsteği](../../images/get_on_postman.png)

Sabit örnek verileri göstermek yerine Flask uygulamasını MongoDB ile bağlayalım ve verileri doğrudan MongoDB veritabanından çekelim.

```py
# flask'ı içe aktaralım

from flask import Flask,  Response
import json
import pymongo
import os

app = Flask(__name__)

#
MONGODB_URI='mongodb+srv://asabeneh:your_password@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme

@app.route('/api/v1.0/students', methods = ['GET'])
def students ():

    return Response(json.dumps(student), mimetype='application/json')


if __name__ == '__main__':
    # yayına alma (deployment) için
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

Flask uygulamasını bağlayarak `thirty_days_of_python` veritabanındaki `students` koleksiyonu verilerini çekebiliriz:

```sh
[
    {
        "_id": {
            "$oid": "5df68a21f106fe2d315bbc8b"
        },
        "name": "Asabeneh",
        "country": "Finland",
        "city": "Helsinki",
        "age": 38
    },
    {
        "_id": {
            "$oid": "5df68a23f106fe2d315bbc8c"
        },
        "name": "David",
        "country": "UK",
        "city": "London",
        "age": 34
    },
    {
        "_id": {
            "$oid": "5df68a23f106fe2d315bbc8e"
        },
        "name": "Sami",
        "country": "Finland",
        "city": "Helsinki",
        "age": 25
    }
]
```

### Kimlik (ID) ile Belge Getirme

Bir kimlik (`id`) kullanarak tek bir belgeye erişebiliriz; Asabeneh kaydına kendi kimliğini kullanarak erişelim:
http://localhost:5000/api/v1.0/students/5df68a21f106fe2d315bbc8b

```py
# flask'ı içe aktaralım

from flask import Flask,  Response
import json
from bson.objectid import ObjectId
import json
from bson.json_util import dumps
import pymongo
import os

app = Flask(__name__)

#
MONGODB_URI='mongodb+srv://asabeneh:your_password@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme

@app.route('/api/v1.0/students', methods = ['GET'])
def students ():

    return Response(json.dumps(student), mimetype='application/json')
@app.route('/api/v1.0/students/<id>', methods = ['GET'])
def single_student (id):
    student = db.students.find({'_id':ObjectId(id)})
    return Response(dumps(student), mimetype='application/json')

if __name__ == '__main__':
    # yayına alma (deployment) için
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

```sh
[
    {
        "_id": {
            "$oid": "5df68a21f106fe2d315bbc8b"
        },
        "name": "Asabeneh",
        "country": "Finland",
        "city": "Helsinki",
        "age": 38
    }
]
```

### POST Kullanarak Veri Oluşturma

Yeni veri oluşturmak için POST istek metodunu kullanırız.

```py
# flask'ı içe aktaralım

from flask import Flask,  Response
import json
from bson.objectid import ObjectId
import json
from bson.json_util import dumps
import pymongo
from datetime import datetime
import os

app = Flask(__name__)

#
MONGODB_URI='mongodb+srv://asabeneh:your_password@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme

@app.route('/api/v1.0/students', methods = ['GET'])
def students ():

    return Response(json.dumps(student), mimetype='application/json')
@app.route('/api/v1.0/students/<id>', methods = ['GET'])
def single_student (id):
    student = db.students.find({'_id':ObjectId(id)})
    return Response(dumps(student), mimetype='application/json')
@app.route('/api/v1.0/students', methods = ['POST'])
def create_student ():
    name = request.form['name']
    country = request.form['country']
    city = request.form['city']
    skills = request.form['skills'].split(', ')
    bio = request.form['bio']
    birthyear = request.form['birthyear']
    created_at = datetime.now()
    student = {
        'name': name,
        'country': country,
        'city': city,
        'birthyear': birthyear,
        'skills': skills,
        'bio': bio,
        'created_at': created_at

    }
    db.students.insert_one(student)
    return ;
def update_student (id):
if __name__ == '__main__':
    # yayına alma (deployment) için
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

### PUT Kullanarak Güncelleme

```py
# flask'ı içe aktaralım

from flask import Flask,  Response
import json
from bson.objectid import ObjectId
import json
from bson.json_util import dumps
import pymongo
from datetime import datetime
import os

app = Flask(__name__)

#
MONGODB_URI='mongodb+srv://asabeneh:your_password@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme

@app.route('/api/v1.0/students', methods = ['GET'])
def students ():

    return Response(json.dumps(student), mimetype='application/json')
@app.route('/api/v1.0/students/<id>', methods = ['GET'])
def single_student (id):
    student = db.students.find({'_id':ObjectId(id)})
    return Response(dumps(student), mimetype='application/json')
@app.route('/api/v1.0/students', methods = ['POST'])
def create_student ():
    name = request.form['name']
    country = request.form['country']
    city = request.form['city']
    skills = request.form['skills'].split(', ')
    bio = request.form['bio']
    birthyear = request.form['birthyear']
    created_at = datetime.now()
    student = {
        'name': name,
        'country': country,
        'city': city,
        'birthyear': birthyear,
        'skills': skills,
        'bio': bio,
        'created_at': created_at

    }
    db.students.insert_one(student)
    return
@app.route('/api/v1.0/students/<id>', methods = ['PUT']) # bu dekoratör güncelleme yönlendirmesini oluşturur
def update_student (id):
    query = {"_id":ObjectId(id)}
    name = request.form['name']
    country = request.form['country']
    city = request.form['city']
    skills = request.form['skills'].split(', ')
    bio = request.form['bio']
    birthyear = request.form['birthyear']
    created_at = datetime.now()
    student = {
        'name': name,
        'country': country,
        'city': city,
        'birthyear': birthyear,
        'skills': skills,
        'bio': bio,
        'created_at': created_at

    }
    db.students.update_one(query, student)
    # return Response(dumps({"result":"a new student has been created"}), mimetype='application/json')
    return
def update_student (id):
if __name__ == '__main__':
    # yayına alma (deployment) için
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

### DELETE Kullanarak Belge Silme

```py
# flask'ı içe aktaralım

from flask import Flask,  Response
import json
from bson.objectid import ObjectId
import json
from bson.json_util import dumps
import pymongo
from datetime import datetime
import os

app = Flask(__name__)

#
MONGODB_URI='mongodb+srv://asabeneh:your_password@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority'
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python'] # veritabanına erişme

@app.route('/api/v1.0/students', methods = ['GET'])
def students ():

    return Response(json.dumps(student), mimetype='application/json')
@app.route('/api/v1.0/students/<id>', methods = ['GET'])
def single_student (id):
    student = db.students.find({'_id':ObjectId(id)})
    return Response(dumps(student), mimetype='application/json')
@app.route('/api/v1.0/students', methods = ['POST'])
def create_student ():
    name = request.form['name']
    country = request.form['country']
    city = request.form['city']
    skills = request.form['skills'].split(', ')
    bio = request.form['bio']
    birthyear = request.form['birthyear']
    created_at = datetime.now()
    student = {
        'name': name,
        'country': country,
        'city': city,
        'birthyear': birthyear,
        'skills': skills,
        'bio': bio,
        'created_at': created_at

    }
    db.students.insert_one(student)
    return
@app.route('/api/v1.0/students/<id>', methods = ['PUT']) # bu dekoratör güncelleme yönlendirmesini oluşturur
def update_student (id):
    query = {"_id":ObjectId(id)}
    name = request.form['name']
    country = request.form['country']
    city = request.form['city']
    skills = request.form['skills'].split(', ')
    bio = request.form['bio']
    birthyear = request.form['birthyear']
    created_at = datetime.now()
    student = {
        'name': name,
        'country': country,
        'city': city,
        'birthyear': birthyear,
        'skills': skills,
        'bio': bio,
        'created_at': created_at

    }
    db.students.update_one(query, student)
    # return Response(dumps({"result":"a new student has been created"}), mimetype='application/json')
    return
@app.route('/api/v1.0/students/<id>', methods = ['PUT']) # bu dekoratör güncelleme yönlendirmesini oluşturur
def update_student (id):
    query = {"_id":ObjectId(id)}
    name = request.form['name']
    country = request.form['country']
    city = request.form['city']
    skills = request.form['skills'].split(', ')
    bio = request.form['bio']
    birthyear = request.form['birthyear']
    created_at = datetime.now()
    student = {
        'name': name,
        'country': country,
        'city': city,
        'birthyear': birthyear,
        'skills': skills,
        'bio': bio,
        'created_at': created_at

    }
    db.students.update_one(query, student)
    # return Response(dumps({"result":"a new student has been created"}), mimetype='application/json')
    return ;
@app.route('/api/v1.0/students/<id>', methods = ['DELETE'])
def delete_student (id):
    db.students.delete_one({"_id":ObjectId(id)})
    return
if __name__ == '__main__':
    # yayına alma (deployment) için
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

## 💻 Alıştırmalar: 29. Gün

1. Yukarıdaki örneği uygulayın ve [şu projeyi](https://thirtydayofpython-api.herokuapp.com/) geliştirin.

🎉 TEBRİKLER! 🎉

[<< 28. Gün](../28_Day_API/28_API.md) | [30. Gün >>](../30_Day_Conclusions/30_conclusions.md)
