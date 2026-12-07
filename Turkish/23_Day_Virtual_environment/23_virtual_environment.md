<div align="center">
  <h1> 30 Günde Python: 23. Gün - Sanal Ortam (Virtual Environment)</h1>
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

[<< 22. Gün](../22_Day_Web_scraping/22_web_scraping.md) | [24. Gün >>](../24_Day_Statistics/24_statistics.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 23. Gün](#-23-gün)
  - [Sanal Ortam Kurulumu](#sanal-ortam-kurulumu)
  - [💻 Alıştırmalar: 23. Gün](#-alıştırmalar-23-gün)

# 📘 23. Gün

## Sanal Ortam Kurulumu

Bir projeye başlarken sanal bir ortama (*virtual environment*) sahip olmak çok daha iyidir. Sanal ortam, yalıtılmış veya bağımsız bir çalışma ortamı oluşturmamıza yardımcı olur. Bu sayede projeler arasındaki bağımlılık çakışmalarını önleyebiliriz. Terminalinize `pip freeze` yazarsanız bilgisayarınızda kurulu olan tüm paketleri görürsünüz. `virtualenv` kullanırsak yalnızca o projeye özgü paketlere erişiriz. Terminalinizi açın ve `virtualenv` paketini kurun:

```sh
asabeneh@Asabeneh:~$ pip install virtualenv
```

`30DaysOfPython` klasörünün içinde bir `flask_project` klasörü oluşturun.

`virtualenv` paketini kurduktan sonra proje klasörünüze gidin ve aşağıdaki komutu yazarak bir sanal ortam oluşturun:

Mac/Linux için:
```sh
asabeneh@Asabeneh:~/Desktop/30DaysOfPython/flask_project\$ virtualenv venv

```

Windows için:
```sh
C:\Users\User\Documents\30DaysOfPython\flask_project>python -m venv venv
```

Yeni sanal ortamı `venv` olarak adlandırmayı tercih ediyorum, ancak farklı bir isim vermekte özgürsünüz. `ls` (veya Windows komut istemi için `dir`) komutunu kullanarak `venv` klasörünün oluşturulup oluşturulmadığını kontrol edelim.

```sh
asabeneh@Asabeneh:~/Desktop/30DaysOfPython/flask_project$ ls
venv/
```

Proje klasörümüzde aşağıdaki komutu yazarak sanal ortamı etkinleştirelim (*activate*).

Mac/Linux için:
```sh
asabeneh@Asabeneh:~/Desktop/30DaysOfPython/flask_project$ source venv/bin/activate
```
Windows'ta sanal ortamın etkinleştirilmesi Windows PowerShell ve Git Bash üzerinde farklılık gösterebilir.

Windows PowerShell için:
```sh
C:\Users\User\Documents\30DaysOfPython\flask_project> venv\Scripts\activate
```

Windows Git Bash için:
```sh
C:\Users\User\Documents\30DaysOfPython\flask_project> venv\Scripts\. activate
```

Etkinleştirme komutunu yazdıktan sonra proje dizininizin başında `venv` görünecektir. Aşağıdaki örneğe bakın:

```sh
(venv) asabeneh@Asabeneh:~/Desktop/30DaysOfPython/flask_project$
```

Şimdi `pip freeze` yazarak bu projedeki mevcut paketleri kontrol edelim. Herhangi bir paket görmeyeceksiniz.

Küçük bir Flask projesi yapacağımız için bu projeye `flask` paketini kuralım.

```sh
(venv) asabeneh@Asabeneh:~/Desktop/30DaysOfPython/flask_project$ pip install Flask
```

Şimdi projede kurulu paketlerin listesini görmek için `pip freeze` yazalım:

```sh
(venv) asabeneh@Asabeneh:~/Desktop/30DaysOfPython/flask_project$ pip freeze
Click==7.0
Flask==1.1.1
itsdangerous==1.1.0
Jinja2==2.10.3
MarkupSafe==1.1.1
Werkzeug==0.16.0
```

İşiniz bittiğinde _deactivate_ komutunu kullanarak etkin sanal ortamı devre dışı bırakmalısınız.

```sh
(venv) asabeneh@Asabeneh:~/Desktop/30DaysOfPython$ deactivate
```

Flask ile çalışmak için gerekli modüller kuruldu. Artık proje dizininiz bir Flask projesi için hazır. Sanal ortamı GitHub'a göndermemek için `venv` klasörünü `.gitignore` dosyanıza eklemelisiniz.

## 💻 Alıştırmalar: 23. Gün

1. Yukarıda verilen örneği temel alarak sanal ortama sahip bir proje dizini oluşturun.

🎉 TEBRİKLER! 🎉

[<< 22. Gün](../22_Day_Web_scraping/22_web_scraping.md) | [24. Gün >>](../24_Day_Statistics/24_statistics.md)
