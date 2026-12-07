<div align="center">
  <h1> 30 Günde Python: 28. Gün - API</h1>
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

[<< 27. Gün](../27_Day_Python_with_mongodb/27_python_with_mongodb.md) | [29. Gün >>](../29_Day_Building_API/29_building_API.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 28. Gün](#-28-gün)
- [Uygulama Programlama Arayüzü (API)](#uygulama-programlama-arayüzü-api)
  - [API](#api)
  - [API Oluşturma](#api-oluşturma)
  - [HTTP (Hiper Metin Transfer Protokolü)](#http-hiper-metin-transfer-protokolü)
  - [HTTP'nin Yapısı](#httpnin-yapısı)
  - [İlk İstek Satırı (Durum Satırı)](#i̇lk-i̇stek-satırı-durum-satırı)
    - [İlk Yanıt Satırı (Durum Satırı)](#i̇lk-yanıt-satırı-durum-satırı)
    - [Başlık Alanları (Header Fields)](#başlık-alanları-header-fields)
    - [Mesaj Gövdesi (Message Body)](#mesaj-gövdesi-message-body)
    - [İstek Metotları (Request Methods)](#i̇stek-metotları-request-methods)
  - [💻 Alıştırmalar: 28. Gün](#-alıştırmalar-28-gün)

# 📘 28. Gün

# Uygulama Programlama Arayüzü (API)

## API

API, *Application Programming Interface* (Uygulama Programlama Arayüzü) ifadesinin kısaltmasıdır. Bu bölümde ele alacağımız API türü Web API'leri olacaktır.
Web API'leri, bir kuruluş ile o kuruluşun varlıklarını kullanan uygulamalar arasındaki etkileşimlerin gerçekleştiği tanımlanmış arayüzlerdir; aynı zamanda işlevsel sağlayıcıyı belirleyen ve API kullanıcıları için servis yolunu veya URL'yi dışa açan bir Hizmet Düzeyi Anlaşması (Service Level Agreement - SLA) niteliği taşır.

Web geliştirme bağlamında API, Hiper Metin Transfer Protokolü (HTTP) istek mesajları gibi bir dizi teknik belirtim ile birlikte genellikle XML veya JavaScript Nesne Gösterimi (JSON) biçimindeki yanıt mesajlarının yapısının bir tanımı olarak ifade edilir.

Web API'leri, zaman içinde Basit Nesne Erişim Protokolü (SOAP) tabanlı web servislerinden ve servis yönelimli mimariden (SOA) uzaklaşarak daha doğrudan olan Temsili Durum Transferi (REST) tarzı web kaynaklarına yönelmiştir.

Sosyal medya servislerinde Web API'leri, web topluluklarının farklı topluluklar ve platformlar arasında içerik ve veri paylaşmasına olanak tanımıştır.

API kullanılarak bir yerde dinamik olarak oluşturulan içerik, web üzerindeki birden fazla konuma gönderilebilir ve oralarda güncellenebilir.

Örneğin Twitter'ın REST API'si geliştiricilerin temel Twitter verilerine erişmesine olanak tanırken, Arama API'si (Search API) geliştiricilerin Twitter Arama ve gündem (trends) verileriyle etkileşim kurması için metotlar sunar.

Pek çok uygulama API uç noktaları (endpoints) sağlar. Buna örnek olarak [ülkeler API'si](https://restcountries.eu/rest/v2/all) ve [kedi ırkları API'si](https://api.thecatapi.com/v1/breeds) verilebilir.

Bu bölümde verileri okumak (GET), güncellemek (PUT), oluşturmak (POST) ve silmek (DELETE) için HTTP istek metotlarını kullanan RESTful API kavramını ele alacağız.

## API Oluşturma

RESTful API, veriler üzerinde GET, PUT, POST ve DELETE işlemleri yapmak için HTTP isteklerini kullanan bir uygulama programlama arayüzüdür (API). Önceki bölümlerde Python, Flask ve MongoDB hakkında bilgi edindik. Edindiğimiz bu bilgileri Python Flask ve MongoDB veritabanını kullanarak bir RESTful API geliştirmek için kullanacağız. CRUD (Create - Oluşturma, Read - Okuma, Update - Güncelleme, Delete - Silme) işlemlerine sahip olan her uygulamanın veritabanında veri oluşturmak, veri almak, veriyi güncellemek veya veriyi silmek için bir API'si bulunur.

Bir API oluşturmak için HTTP protokolünü ve HTTP istek-yanıt döngüsünü iyi anlamak faydalıdır.

## HTTP (Hiper Metin Transfer Protokolü)

HTTP, bir istemci (client) ile bir sunucu (server) arasında yerleşik bir iletişim protokolüdür. Bu senaryoda istemci bir tarayıcı, sunucu ise verilere eriştiğiniz yerdir. HTTP; HTML dosyaları, görsel dosyaları, sorgu sonuçları, betikler veya diğer dosya türleri fark etmeksizin World Wide Web üzerindeki kaynakları iletmek için kullanılan bir ağ protokolüdür.

Tarayıcı bir HTTP istemcisidir çünkü bir HTTP sunucusuna (Web sunucusuna) istekler gönderir ve sunucu da bu isteklere karşılık yanıtları istemciye geri gönderir.

## HTTP'nin Yapısı

HTTP, istemci-sunucu modelini kullanır. Bir HTTP istemcisi bağlantı açar ve HTTP sunucusuna bir istek mesajı gönderir; HTTP sunucusu da istenen kaynakları içeren yanıt mesajını döndürür. İstek-yanıt döngüsü tamamlandığında sunucu bağlantıyı kapatır.

![HTTP İstek Yanıt Döngüsü](../../images/http_request_response_cycle.png)

İstek ve yanıt mesajlarının biçimi birbirine benzer. Her iki mesaj türü de şunlara sahiptir:

- bir başlangıç satırı (initial line),
- sıfır veya daha fazla başlık satırı (header lines),
- boş bir satır (yalnızca tek başına CRLF), ve
- isteğe bağlı bir mesaj gövdesi (örneğin bir dosya, sorgu verisi veya sorgu çıktısı).

Şu siteyi ziyaret ederek istek ve yanıt mesajlarına ait bir örneği inceleyelim: https://thirtydaysofpython-v1-final.herokuapp.com/. Bu site Heroku'nun ücretsiz dyno hizmeti üzerinde yayına alınmıştır ve yoğun istek alan bazı aylarda çalışmayabilir. Sunucunun her zaman kesintisiz çalışmasını sağlamak için bu çalışmayı destekleyebilirsiniz.

![İstek ve Yanıt Başlığı](../../images/request_response_header.png)

## İlk İstek Satırı (Durum Satırı)

İlk istek satırı, yanıt satırından farklıdır.
Bir istek satırı boşluklarla ayrılmış üç bölümden oluşur:

- metot adı (GET, POST, HEAD)
- istenen kaynağın yolu (path),
- kullanılan HTTP sürümü. Örn: `GET / HTTP/1.1`

GET, kaynağı almaya veya okumaya yardımcı olan en yaygın HTTP metodudur; POST ise yeni bir kaynak oluşturmak için yaygın olarak kullanılan istek metodudur.

### İlk Yanıt Satırı (Durum Satırı)

Durum satırı (status line) olarak adlandırılan ilk yanıt satırı da boşluklarla ayrılmış üç bölümden oluşur:

- HTTP sürümü
- İsteğin sonucunu bildiren yanıt durum kodu (status code) ve bu durum kodunu açıklayan neden ifadesi. Durum satırlarına örnekler:
  `HTTP/1.0 200 OK`
  veya
  `HTTP/1.0 404 Not Found`
  Notlar:

En yaygın durum kodları şunlardır:
`200 OK`: İstek başarılı oldu ve elde edilen kaynak (örneğin dosya veya betik çıktısı) mesaj gövdesinde döndürüldü.
`500 Server Error`: Sunucu Hatası
HTTP durum kodlarının tam listesine [buradan](https://httpstatuses.com/) ulaşabilirsiniz. Ayrıca eğlenceli bir versiyonuna [buradan](https://httpstatusdogs.com/) da göz atabilirsiniz.

### Başlık Alanları (Header Fields)

Yukarıdaki ekran görüntüsünde gördüğünüz gibi başlık satırları; istek veya yanıt hakkında ya da mesaj gövdesinde gönderilen nesne hakkında bilgi sağlar.

```sh
GET / HTTP/1.1
Host: thirtydaysofpython-v1-final.herokuapp.com
Connection: keep-alive
Pragma: no-cache
Cache-Control: no-cache
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_14_6) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/79.0.3945.79 Safari/537.36
Sec-Fetch-User: ?1
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9
Sec-Fetch-Site: same-origin
Sec-Fetch-Mode: navigate
Referer: https://thirtydaysofpython-v1-final.herokuapp.com/post
Accept-Encoding: gzip, deflate, br
Accept-Language: en-GB,en;q=0.9,fi-FI;q=0.8,fi;q=0.7,en-CA;q=0.6,en-US;q=0.5,fr;q=0.4
```

### Mesaj Gövdesi (Message Body)

Bir HTTP mesajı, başlık satırlarından sonra gönderilen bir veri gövdesine sahip olabilir. Bir yanıtta burası, istenen kaynağın istemciye döndürüldüğü yerdir (mesaj gövdesinin en yaygın kullanımı budur) veya bir hata varsa açıklayıcı metin burada yer alabilir. Bir istekte ise kullanıcı tarafından girilen verilerin veya yüklenen dosyaların sunucuya gönderildiği kısımdır.

Bir HTTP mesajı gövde içeriyorsa mesajda genellikle bu gövdeyi tanımlayan başlık satırları bulunur. Özellikle:

`Content-Type:` başlığı, gövdedeki verinin MIME türünü belirtir (`text/html`, `application/json`, `text/plain`, `text/css`, `image/gif`).
`Content-Length:` başlığı, gövdedeki bayt (byte) sayısını belirtir.

### İstek Metotları (Request Methods)

GET, POST, PUT ve DELETE; bir API veya CRUD işlemleri içeren bir uygulama geliştirirken uygulayacağımız HTTP istek metotlarıdır.

1. GET: GET metodu, belirtilen bir URI kullanılarak ilgili sunucudan bilgi almak ve veri çekmek için kullanılır. GET kullanan istekler yalnızca veri getirmelidir ve veri üzerinde başka hiçbir yan etki oluşturmamalıdır.

2. POST: POST isteği veri oluşturmak ve sunucuya veri göndermek için kullanılır; örneğin HTML formları aracılığıyla yeni bir gönderi oluşturma, dosya yükleme vb. işlemler.

3. PUT: Hedef kaynağın mevcut tüm temsillerini yüklenen içerikle değiştirir; veriyi değiştirmek veya güncellemek için kullanırız.

4. DELETE: Veriyi siler.

## 💻 Alıştırmalar: 28. Gün

1. API ve HTTP hakkında okuma ve araştırma yapın.

🎉 TEBRİKLER! 🎉

[<< 27. Gün](../27_Day_Python_with_mongodb/27_python_with_mongodb.md) | [29. Gün >>](../29_Day_Building_API/29_building_API.md)
