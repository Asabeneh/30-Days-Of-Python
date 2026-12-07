<div align="center">
  <h1> 30 Günde Python: 26. Gün - Python ile Web</h1>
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

[<< 25. Gün](../25_Day_Pandas/25_pandas.md) | [27. Gün >>](../27_Day_Python_with_mongodb/27_python_with_mongodb.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 26. Gün](#-26-gün)
  - [Python ile Web](#python-ile-web)
    - [Flask](#flask)
      - [Klasör Yapısı](#klasör-yapısı)
    - [Proje Dizinini Hazırlama](#proje-dizinini-hazırlama)
    - [Yönlendirmeler (Routes) Oluşturma](#yönlendirmeler-routes-oluşturma)
    - [Şablonlar (Templates) Oluşturma](#şablonlar-templates-oluşturma)
    - [Python Betiği](#python-betiği)
    - [Gezinme (Navigation)](#gezinme-navigation)
    - [Düzen Şablonu (Layout) Oluşturma](#düzen-şablonu-layout-oluşturma)
      - [Statik Dosya Sunma](#statik-dosya-sunma)
    - [Yayına Alma (Deployment)](#yayına-alma-deployment)
      - [Heroku Hesabı Oluşturma](#heroku-hesabı-oluşturma)
      - [Heroku'ya Giriş Yapma](#herokuya-giriş-yapma)
      - [requirements.txt ve Procfile Oluşturma](#requirementstxt-ve-procfile-oluşturma)
      - [Projeyi Heroku'ya Gönderme](#projeyi-herokuya-gönderme)
  - [Alıştırmalar: 26. Gün](#alıştırmalar-26-gün)

# 📘 26. Gün

## Python ile Web

Python genel amaçlı bir programlama dilidir ve pek çok farklı alanda kullanılabilir. Bu bölümde Python'u web geliştirme için nasıl kullanacağımızı göreceğiz. Python ekosisteminde birçok web çatısı (framework) bulunmaktadır. Django ve Flask bunların en popüler olanlarıdır. Bugün web geliştirme için Flask'ı nasıl kullanacağımızı öğreneceğiz.

### Flask

Flask, Python ile yazılmış bir web geliştirme çatısıdır. Flask, Jinja2 şablon motorunu (template engine) kullanır. Flask aynı zamanda React gibi diğer modern ön yüz (front-end) kütüphaneleriyle birlikte de kullanılabilir.

Henüz `virtualenv` paketini kurmadıysanız önce onu kurun. Sanal ortam (virtual environment), proje bağımlılıklarını yerel makinedeki diğer bağımlılıklardan yalıtmamıza olanak tanır.

#### Klasör Yapısı

Tüm adımları tamamladıktan sonra proje dosya yapınız aşağıdaki gibi görünmelidir:

```sh

├── Procfile
├── app.py
├── env
│   ├── bin
├── requirements.txt
├── static
│   └── css
│       └── main.css
└── templates
    ├── about.html
    ├── home.html
    ├── layout.html
    ├── post.html
    └── result.html
```

### Proje Dizinini Hazırlama

Flask'a başlamak için aşağıdaki adımları izleyin.

Adım 1: Aşağıdaki komutu kullanarak `virtualenv` paketini kurun.

```sh
pip install virtualenv
```

Adım 2:

```sh
asabeneh@Asabeneh:~/Desktop$ mkdir python_for_web
asabeneh@Asabeneh:~/Desktop$ cd python_for_web/
asabeneh@Asabeneh:~/Desktop/python_for_web$ virtualenv venv
asabeneh@Asabeneh:~/Desktop/python_for_web$ source venv/bin/activate
(env) asabeneh@Asabeneh:~/Desktop/python_for_web$ pip freeze
(env) asabeneh@Asabeneh:~/Desktop/python_for_web$ pip install Flask
(env) asabeneh@Asabeneh:~/Desktop/python_for_web$ pip freeze
Click==7.0
Flask==1.1.1
itsdangerous==1.1.0
Jinja2==2.10.3
MarkupSafe==1.1.1
Werkzeug==0.16.0
(env) asabeneh@Asabeneh:~/Desktop/python_for_web$
```

`python_for_web` adında bir proje dizini oluşturduk. Projenin içinde *venv* adında bir sanal ortam oluşturduk; istediğiniz herhangi bir ismi verebilirsiniz ancak ben _venv_ olarak adlandırmayı tercih ediyorum. Ardından sanal ortamı etkinleştirdik. Proje dizininde kurulu paketleri kontrol etmek için `pip freeze` komutunu kullandık. Henüz hiçbir paket kurulmadığı için ilk `pip freeze` çıktısı boş geldi.

Şimdi proje dizininde `app.py` dosyasını oluşturalım ve aşağıdaki kodu yazalım. `app.py` dosyası projedeki ana dosya olacaktır. Aşağıdaki kodda `flask` modülü ve `os` modülü yer almaktadır.

### Yönlendirmeler (Routes) Oluşturma

Ana sayfa yönlendirmesi (home route):

```py
# flask'ı içe aktaralım
from flask import Flask
import os # işletim sistemi modülünü içe aktarma

app = Flask(__name__)

@app.route('/') # bu dekoratör ana sayfa yönlendirmesini (home route) oluşturur
def home ():
    return '<h1>Welcome</h1>'

if __name__ == '__main__':
    # yayına alma (deployment) için environ kullanıyoruz
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

Flask uygulamasını çalıştırmak için ana Flask uygulama dizininde `python app.py` komutunu yazın.

_python app.py_ komutunu çalıştırdıktan sonra tarayıcınızdan `localhost:5000` adresini kontrol edin.

Şimdi ek bir yönlendirme (route) daha ekleyelim.
Hakkımızda yönlendirmesi (`about` route) oluşturma:

```py
# flask'ı içe aktaralım
from flask import Flask
import os # işletim sistemi modülünü içe aktarma

app = Flask(__name__)

@app.route('/') # bu dekoratör ana sayfa yönlendirmesini (home route) oluşturur
def home ():
    return '<h1>Welcome</h1>'

@app.route('/about')
def about():
    return '<h1>About us</h1>'

if __name__ == '__main__':
    # yayına alma (deployment) için environ kullanıyoruz
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

Yukarıdaki koda `about` yönlendirmesini ekledik. Peki düz metin (string) yerine bir HTML dosyası işlemek (render etmek) istersek ne yapacağız? *render_template* fonksiyonunu kullanarak HTML dosyalarını işlemek mümkündür. Proje dizininde `templates` adında bir klasör oluşturalım ve içine `home.html` ile `about.html` dosyalarını ekleyelim. Ayrıca `flask` içinden *render_template* fonksiyonunu da içe aktaralım.

### Şablonlar (Templates) Oluşturma

HTML dosyalarını `templates` klasörünün içinde oluşturun.

home.html

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Home</title>
  </head>

  <body>
    <h1>Welcome Home</h1>
  </body>
</html>
```

about.html

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>About</title>
  </head>

  <body>
    <h1>About Us</h1>
  </body>
</html>
```

### Python Betiği

app.py

```py
# flask'ı içe aktaralım
from flask import Flask, render_template
import os # işletim sistemi modülünü içe aktarma

app = Flask(__name__)

@app.route('/') # bu dekoratör ana sayfa yönlendirmesini (home route) oluşturur
def home ():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    # yayına alma (deployment) için environ kullanıyoruz
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

Gördüğünüz gibi farklı sayfalara gitmek veya sayfalar arasında gezinmek için bir gezinme menüsüne (navigation) ihtiyacımız var. Her sayfaya bağlantı ekleyelim ya da her sayfada kullanacağımız ortak bir düzen şablonu (layout) oluşturalım.

### Gezinme (Navigation)

```html
<ul>
  <li><a href="/">Home</a></li>
  <li><a href="/about">About</a></li>
</ul>
```

Artık yukarıdaki bağlantıları kullanarak sayfalar arasında geçiş yapabiliriz. Şimdi form verilerini işleyecek ek bir sayfa daha oluşturalım. İstediğiniz adı verebilirsiniz; ben `post.html` adını vermeyi tercih ediyorum.

Jinja2 şablon motorunu kullanarak HTML dosyalarına dinamik veri aktarabiliriz.

```py
# flask'ı içe aktaralım
from flask import Flask, render_template, request, redirect, url_for
import os # işletim sistemi modülünü içe aktarma

app = Flask(__name__)

@app.route('/') # bu dekoratör ana sayfa yönlendirmesini (home route) oluşturur
def home ():
    techs = ['HTML', 'CSS', 'Flask', 'Python']
    name = '30 Days Of Python Programming'
    return render_template('home.html', techs=techs, name = name, title = 'Home')

@app.route('/about')
def about():
    name = '30 Days Of Python Programming'
    return render_template('about.html', name = name, title = 'About Us')

@app.route('/post')
def post():
    name = 'Text Analyzer'
    return render_template('post.html', name = name, title = name)


if __name__ == '__main__':
    # yayına alma (deployment) için
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

Şablon dosyalarına da göz atalım:

home.html

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Home</title>
  </head>

  <body>
    <ul>
      <li><a href="/">Home</a></li>
      <li><a href="/about">About</a></li>
    </ul>
    <h1>Welcome to {{name}}</h1>
     <ul>
    {% for tech in techs %}
      <li>{{tech}}</li>
    {% endfor %}
    </ul>
  </body>
</html>
```

about.html

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>About Us</title>
  </head>

  <body>
    <ul>
      <li><a href="/">Home</a></li>
      <li><a href="/about">About</a></li>
    </ul>
    <h1>About Us</h1>
    <h2>{{name}}</h2>
  </body>
</html>
```

### Düzen Şablonu (Layout) Oluşturma

Şablon dosyalarında çok fazla tekrar eden kod var; ortak bir düzen şablonu (layout) yazarak bu tekrarı ortadan kaldırabiliriz. `templates` klasörünün içinde `layout.html` dosyasını oluşturalım.
Bu düzen şablonunu oluşturduktan sonra diğer tüm şablon dosyalarına dahil edeceğiz.

#### Statik Dosya Sunma

Proje dizininizde `static` adında bir klasör oluşturun. `static` klasörünün içinde `css` veya `styles` adında bir klasör oluşturun ve bir CSS stil dosyası ekleyin. Statik dosyaları sunmak için *url_for* fonksiyonunu kullanırız.

layout.html

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <link
      href="https://fonts.googleapis.com/css?family=Lato:300,400|Nunito:300,400|Raleway:300,400,500&display=swap"
      rel="stylesheet"
    />
    <link
      rel="stylesheet"
      href="{{ url_for('static', filename='css/main.css') }}"
    />
    {% if title %}
    <title>30 Days of Python - {{ title}}</title>
    {% else %}
    <title>30 Days of Python</title>
    {% endif %}
  </head>

  <body>
    <header>
      <div class="menu-container">
        <div>
          <a class="brand-name nav-link" href="/">30DaysOfPython</a>
        </div>
        <ul class="nav-lists">
          <li class="nav-list">
            <a class="nav-link active" href="{{ url_for('home') }}">Home</a>
          </li>
          <li class="nav-list">
            <a class="nav-link active" href="{{ url_for('about') }}">About</a>
          </li>
          <li class="nav-list">
            <a class="nav-link active" href="{{ url_for('post') }}"
              >Text Analyzer</a
            >
          </li>
        </ul>
      </div>
    </header>
    <main>
      {% block content %} {% endblock %}
    </main>
  </body>
</html>
```

Şimdi diğer şablon dosyalarındaki tüm tekrar eden kodları kaldıralım ve `layout.html` şablonunu içe aktaralım. Bağlantılardaki `href` özniteliği, her bir gezinme bağlantısını ilgili yönlendirme fonksiyonunun adına bağlamak için _url_for_ fonksiyonunu kullanır.

home.html

```html
{% extends 'layout.html' %} {% block content %}
<div class="container">
  <h1>Welcome to {{name}}</h1>
  <p>
    This application clean texts and analyse the number of word, characters and
    most frequent words in the text. Check it out by click text analyzer at the
    menu. You need the following technologies to build this web application:
  </p>
  <ul class="tech-lists">
    {% for tech in techs %}
    <li class="tech">{{tech}}</li>

    {% endfor %}
  </ul>
</div>

{% endblock %}
```

about.html

```html
{% extends 'layout.html' %} {% block content %}
<div class="container">
  <h1>About {{name}}</h1>
  <p>
    This is a 30 days of python programming challenge. If you have been coding
    this far, you are awesome. Congratulations for the job well done!
  </p>
</div>
{% endblock %}
```

post.html

```html
{% extends 'layout.html' %} {% block content %}
<div class="container">
  <h1>Text Analyzer</h1>
  <form action="https://thirtydaysofpython-v1.herokuapp.com/post" method="POST">
    <div>
      <textarea rows="25" name="content" autofocus></textarea>
    </div>
    <div>
      <input type="submit" class="btn" value="Process Text" />
    </div>
  </form>
</div>

{% endblock %}
```

İstek metotları (request methods): CRUD (Create - Oluşturma, Read - Okuma, Update - Güncelleme, Delete - Silme) işlemlerini yapmamızı sağlayan farklı yaygın HTTP istek metotları (GET, POST, PUT, DELETE) vardır.

`post` yönlendirmesinde isteğin türüne bağlı olarak GET ve POST metotlarını birlikte kullanacağız; aşağıdaki kodda nasıl göründüğünü inceleyin. `request` nesnesi, istek metotlarını yönetmek ve aynı zamanda form verilerine erişmek için kullanılır.
app.py

```py
# flask'ı içe aktaralım
from flask import Flask, render_template, request, redirect, url_for
import os # işletim sistemi modülünü içe aktarma

app = Flask(__name__)
# statik dosyaların önbelleğe alınmasını durdurmak için
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0



@app.route('/') # bu dekoratör ana sayfa yönlendirmesini (home route) oluşturur
def home ():
    techs = ['HTML', 'CSS', 'Flask', 'Python']
    name = '30 Days Of Python Programming'
    return render_template('home.html', techs=techs, name = name, title = 'Home')

@app.route('/about')
def about():
    name = '30 Days Of Python Programming'
    return render_template('about.html', name = name, title = 'About Us')

@app.route('/result')
def result():
    return render_template('result.html')

@app.route('/post', methods= ['GET','POST'])
def post():
    name = 'Text Analyzer'
    if request.method == 'GET':
         return render_template('post.html', name = name, title = name)
    if request.method =='POST':
        content = request.form['content']
        print(content)
        return redirect(url_for('result'))

if __name__ == '__main__':
    # yayına alma (deployment) için
    # hem üretim (production) hem de geliştirme (development) ortamında çalışmasını sağlamak için
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
```

Şimdiye kadar şablonları nasıl kullanacağımızı, şablonlara nasıl veri aktaracağımızı ve ortak bir düzen şablonunu (layout) nasıl oluşturacağımızı gördük.
Şimdi statik dosyayı ele alalım. Proje dizininde `static` adında bir klasör oluşturun ve içine `css` adında bir klasör ekleyin. `css` klasörünün içinde `main.css` dosyasını oluşturun. `main.css` dosyanız `layout.html` şablonuna bağlanacaktır.

CSS dosyasını sıfırdan yazmanıza gerek yok; hazır kopyalayıp kullanabilirsiniz. Şimdi yayına alma (deployment) aşamasına geçelim.

### Yayına Alma (Deployment)

#### Heroku Hesabı Oluşturma

Heroku, hem ön yüz (front-end) hem de tam yığın (fullstack) uygulamalar için ücretsiz yayına alma hizmeti sunar. [Heroku](https://www.heroku.com/) üzerinde bir hesap oluşturun ve bilgisayarınız için Heroku [CLI](https://devcenter.heroku.com/articles/heroku-cli) aracını kurun.
Heroku'yu kurduktan sonra aşağıdaki komutu yazın:

#### Heroku'ya Giriş Yapma

```sh
asabeneh@Asabeneh:~$ heroku login
heroku: Press any key to open up the browser to login or q to exit:
```

Klavyeden herhangi bir tuşa basarak sonucu görelim. Klavyeden herhangi bir tuşa bastığınızda tarayıcıda Heroku giriş sayfası açılacaktır; giriş butonuna tıklayın. Ardından yerel makineniz uzak Heroku sunucusuna bağlanacaktır. Uzak sunucuya bağlandığınızda aşağıdaki çıktıyı göreceksiniz:

```sh
asabeneh@Asabeneh:~$ heroku login
heroku: Press any key to open up the browser to login or q to exit:
Opening browser to https://cli-auth.heroku.com/auth/browser/be12987c-583a-4458-a2c2-ba2ce7f41610
Logging in... done
Logged in as asabeneh@gmail.com
asabeneh@Asabeneh:~$
```

#### requirements.txt ve Procfile Oluşturma

Kodumuzu uzak sunucuya göndermeden önce gereksinim dosyalarına ihtiyacımız vardır:

- requirements.txt
- Procfile

```sh
(env) asabeneh@Asabeneh:~/Desktop/python_for_web$ pip freeze
Click==7.0
Flask==1.1.1
itsdangerous==1.1.0
Jinja2==2.10.3
MarkupSafe==1.1.1
Werkzeug==0.16.0
(env) asabeneh@Asabeneh:~/Desktop/python_for_web$ touch requirements.txt
(env) asabeneh@Asabeneh:~/Desktop/python_for_web$ pip freeze > requirements.txt
(env) asabeneh@Asabeneh:~/Desktop/python_for_web$ cat requirements.txt
Click==7.0
Flask==1.1.1
itsdangerous==1.1.0
Jinja2==2.10.3
MarkupSafe==1.1.1
Werkzeug==0.16.0
(env) asabeneh@Asabeneh:~/Desktop/python_for_web$ touch Procfile
(env) asabeneh@Asabeneh:~/Desktop/python_for_web$ ls
Procfile          env/              static/
app.py            requirements.txt  templates/
(env) asabeneh@Asabeneh:~/Desktop/python_for_web$
```

`Procfile` dosyası, web sunucusunda (bizim durumumuzda Heroku üzerinde) uygulamayı çalıştıracak komutu içerecektir.

```sh
web: python app.py
```

#### Projeyi Heroku'ya Gönderme

Artık proje yayına alınmaya hazır. Uygulamayı Heroku üzerinde yayına alma adımları:

1. `git init`
2. `git add .`
3. `git commit -m "commit message"`
4. `heroku create 'tek kelimelik uygulama adı'`
5. `git push heroku master`
6. `heroku open` (yayına alınan uygulamayı başlatmak için)

Bu adımdan sonra [şunun](http://thirdaysofpython-practice.herokuapp.com/) gibi çalışan bir uygulama elde edeceksiniz.

## Alıştırmalar: 26. Gün

1. [Bu uygulamayı](https://thirtydaysofpython-v1-final.herokuapp.com/) geliştireceksiniz. Geriye yalnızca metin analiz edici (text analyzer) kısmı kaldı.


🎉 TEBRİKLER! 🎉

[<< 25. Gün](../25_Day_Pandas/25_pandas.md) | [27. Gün >>](../27_Day_Python_with_mongodb/27_python_with_mongodb.md)
