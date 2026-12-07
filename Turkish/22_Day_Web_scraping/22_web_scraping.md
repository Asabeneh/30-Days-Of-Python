<div align="center">
  <h1> 30 Günde Python: 22. Gün - Web Kazıma (Web Scraping)</h1>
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

[<< 21. Gün](../21_Day_Classes_and_objects/21_classes_and_objects.md) | [23. Gün >>](../23_Day_Virtual_environment/23_virtual_environment.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 22. Gün](#-22-gün)
  - [Python ile Web Kazıma (Web Scraping)](#python-ile-web-kazıma-web-scraping)
    - [Web Kazıma Nedir?](#web-kazıma-nedir)
  - [💻 Alıştırmalar: 22. Gün](#-alıştırmalar-22-gün)

# 📘 22. Gün

## Python ile Web Kazıma (Web Scraping)

### Web Kazıma Nedir?

İnternet, farklı amaçlar için kullanılabilecek devasa miktarda veriyle doludur. Bu verileri toplamak için bir web sitesinden nasıl veri kazıyacağımızı (*scrape*) bilmemiz gerekir.

Web kazıma (*web scraping*), web sitelerinden veri çıkarma, toplama ve bu verileri yerel bir bilgisayarda veya bir veritabanında saklama işlemidir.

Bu bölümde veri kazımak için `beautifulsoup` ve `requests` paketlerini kullanacağız. Kullandığımız paket sürümü `beautifulsoup 4`'tür.

Web sitelerini kazımaya başlamak için _requests_, _beautifulSoup4_ ve bir _web sitesine_ ihtiyacınız vardır.

```sh
pip install requests
pip install beautifulsoup4
```

Web sitelerinden veri kazımak için HTML etiketleri ve CSS seçicileri hakkında temel bir anlayışa sahip olmak gerekir. Bir web sitesindeki içeriği HTML etiketlerini, sınıfları (`class`) ve/veya kimlikleri (`id`) kullanarak hedefleriz.
`requests` ve `BeautifulSoup` modüllerini içe aktaralım:

```py
import requests
from bs4 import BeautifulSoup
```

Kazıyacağımız web sitesi için `url` değişkenini tanımlayalım.

```py

import requests
from bs4 import BeautifulSoup
url = 'https://archive.ics.uci.edu/ml/datasets.php'

# URL'den veri çekmek için requests get metodunu kullanalım

response = requests.get(url)
# durumu kontrol edelim
status = response.status_code
print(status) # 200, veri çekme işleminin başarılı olduğu anlamına gelir
```

```sh
200
```

Sayfadaki içeriği ayrıştırmak (*parse*) için `BeautifulSoup` kullanalım:

```py
import requests
from bs4 import BeautifulSoup
url = 'https://archive.ics.uci.edu/ml/datasets.php'

response = requests.get(url)
content = response.content # web sitesindeki tüm içeriği alıyoruz
soup = BeautifulSoup(content, 'html.parser') # beautiful soup bize içeriği ayrıştırma imkanı verir
print(soup.title) # <title>UCI Machine Learning Repository: Data Sets</title>
print(soup.title.get_text()) # UCI Machine Learning Repository: Data Sets
print(soup.body) # web sitesindeki tüm sayfa gövdesini verir
print(response.status_code)

tables = soup.find_all('table', {'cellpadding':'3'})
# cellpadding niteliğinin değeri 3 olan tabloyu hedefliyoruz
# id, class veya HTML etiketi kullanarak seçim yapabiliriz; daha fazla bilgi için beautifulsoup dokümantasyonuna bakın
table = tables[0] # sonuç bir listedir, içinden veriyi alıyoruz
for td in table.find('tr').find_all('td'):
    print(td.text)
```

Bu kodu çalıştırırsanız veri çıkarma işleminin yarı yarıya tamamlandığını görebilirsiniz. Alıştırma 1'in bir parçası olduğu için kalan kısmını siz devam ettirebilirsiniz.
Başvuru kaynağı olarak [BeautifulSoup dokümantasyonuna](https://www.crummy.com/software/BeautifulSoup/bs4/doc/#quick-start) göz atabilirsiniz.

🌕 Çok özelsiniz, her gün ilerleme kaydediyorsunuz. Mükemmelliğe giden yolda geriye yalnızca sekiz gününüz kaldı. Şimdi zihninizi ve becerilerinizi geliştirmek için biraz alıştırma yapın.

## 💻 Alıştırmalar: 22. Gün

1. Aşağıdaki web sitesini kazıyın ve veriyi JSON dosyası olarak saklayın (`url = 'http://www.bu.edu/president/boston-university-facts-stats/'`).
2. Bu URL'deki (https://archive.ics.uci.edu/ml/datasets.php) tabloyu çıkarın ve bir JSON dosyasına dönüştürün.
3. Başkanlar tablosunu kazıyın ve veriyi JSON olarak saklayın (https://en.wikipedia.org/wiki/List_of_presidents_of_the_United_States). Tablo çok düzenli bir yapıda değildir ve kazıma işlemi uzun zaman alabilir.

🎉 TEBRİKLER! 🎉

[<< 21. Gün](../21_Day_Classes_and_objects/21_classes_and_objects.md) | [23. Gün >>](../23_Day_Virtual_environment/23_virtual_environment.md)
