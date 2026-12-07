<div align="center">
  <h1> 30 Günde Python: 25. Gün - Pandas</h1>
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

[<< 24. Gün](../24_Day_Statistics/24_statistics.md) | [26. Gün >>](../26_Day_Python_web/26_python_web.md)

![30DaysOfPython](../../images/30DaysOfPython_banner3@2x.png)

- [📘 25. Gün](#-25-gün)
  - [Pandas](#pandas)
    - [Pandas Kurulumu](#pandas-kurulumu)
    - [Pandas'ı İçe Aktarma](#pandası-i̇çe-aktarma)
    - [Varsayılan İndeks ile Pandas Serisi Oluşturma](#varsayılan-i̇ndeks-ile-pandas-serisi-oluşturma)
    - [Özel İndeks ile Pandas Serisi Oluşturma](#özel-i̇ndeks-ile-pandas-serisi-oluşturma)
    - [Sözlükten Pandas Serisi Oluşturma](#sözlükten-pandas-serisi-oluşturma)
    - [Sabit Bir Pandas Serisi Oluşturma](#sabit-bir-pandas-serisi-oluşturma)
    - [Linspace Kullanarak Pandas Serisi Oluşturma](#linspace-kullanarak-pandas-serisi-oluşturma)
  - [DataFrame'ler](#dataframeler)
    - [İç İçe Listelerden DataFrame Oluşturma](#i̇ç-i̇çe-listelerden-dataframe-oluşturma)
    - [Sözlük Kullanarak DataFrame Oluşturma](#sözlük-kullanarak-dataframe-oluşturma)
    - [Sözlük Listesinden DataFrame Oluşturma](#sözlük-listesinden-dataframe-oluşturma)
  - [Pandas Kullanarak CSV Dosyası Okuma](#pandas-kullanarak-csv-dosyası-okuma)
    - [Veri Keşfi](#veri-keşfi)
  - [Bir DataFrame'i Değiştirme](#bir-dataframei-değiştirme)
    - [Bir DataFrame Oluşturma](#bir-dataframe-oluşturma)
    - [Yeni Bir Sütun Ekleme](#yeni-bir-sütun-ekleme)
    - [Sütun Değerlerini Değiştirme](#sütun-değerlerini-değiştirme)
    - [DataFrame Sütunlarını Biçimlendirme](#dataframe-sütunlarını-biçimlendirme)
  - [Sütun Değerlerinin Veri Tiplerini Kontrol Etme](#sütun-değerlerinin-veri-tiplerini-kontrol-etme)
    - [Boolean İndeksleme](#boolean-i̇ndeksleme)
  - [Egzersizler: 25. Gün](#egzersizler-25-gün)

# 📘 25. Gün

## Pandas

Pandas, Python programlama dili için açık kaynaklı, yüksek performanslı, kullanımı kolay veri yapıları ve veri analizi araçları sunan bir kütüphanedir.
Pandas, tablo benzeri verilerle çalışmak üzere tasarlanmış *Series* (Seriler) ve *DataFrame* adlı veri yapılarını ve araçlarını ekler.
Pandas, veri işleme (manipülasyon) için şu araçları sağlar:

- yeniden şekillendirme (reshaping)
- birleştirme (merging)
- sıralama (sorting)
- dilimleme (slicing)
- toplulaştırma (aggregation)
- eksik veri doldurma (imputation).

Anaconda kullanıyorsanız Pandas'ı ayrıca yüklemenize gerek yoktur.

### Pandas Kurulumu

Mac için:
```py
pip install conda
conda install pandas
```

Windows için:
```py
pip install conda
pip install pandas
```

Pandas veri yapısı *Series* ve *DataFrame* temeline dayanır.

Bir *seri (Series)* tek bir *sütundur*; DataFrame ise *serilerin* bir araya gelmesiyle oluşan *çok boyutlu bir tablodur*. Bir Pandas serisi oluşturmak için tek boyutlu diziler oluşturmak üzere NumPy'ı veya bir Python listesini kullanabiliriz.
Bir seri örneği görelim:

İsimler Pandas Serisi

![pandas series](../../images/pandas-series-1.png)

Ülkeler Serisi

![pandas series](../../images/pandas-series-2.png)

Şehirler Serisi

![pandas series](../../images/pandas-series-3.png)

Gördüğünüz gibi, Pandas serisi yalnızca tek bir veri sütunudur. Birden fazla sütuna sahip olmak istiyorsak DataFrame kullanırız. Aşağıdaki örnek Pandas DataFrame yapısını göstermektedir.

Bir Pandas DataFrame örneğine bakalım:

![Pandas data frame](../../images/pandas-dataframe-1.png)

DataFrame, satır ve sütunlardan oluşan bir koleksiyondur. Aşağıdaki tabloya bakın; yukarıdaki örnekten çok daha fazla sütuna sahiptir:

![Pandas data frame](../../images/pandas-dataframe-2.png)

Şimdi, Pandas'ı nasıl içe aktaracağımızı ve Pandas kullanarak Series ile DataFrame'leri nasıl oluşturacağımızı göreceğiz.

### Pandas'ı İçe Aktarma

```python
import pandas as pd # pandas'ı pd olarak içe aktarma
import numpy  as np # numpy'ı np olarak içe aktarma
```

### Varsayılan İndeks ile Pandas Serisi Oluşturma

```python
nums = [1, 2, 3, 4,5]
s = pd.Series(nums)
print(s)
```

```sh
    0    1
    1    2
    2    3
    3    4
    4    5
    dtype: int64
```

### Özel İndeks ile Pandas Serisi Oluşturma

```python
nums = [1, 2, 3, 4, 5]
s = pd.Series(nums, index=[1, 2, 3, 4, 5])
print(s)
```

```sh
    1    1
    2    2
    3    3
    4    4
    5    5
    dtype: int64
```

```python
fruits = ['Orange','Banana','Mango']
fruits = pd.Series(fruits, index=[1, 2, 3])
print(fruits)
```

```sh
    1    Orange
    2    Banana
    3    Mango
    dtype: object
```

### Sözlükten Pandas Serisi Oluşturma

```python
dct = {'name':'Asabeneh','country':'Finland','city':'Helsinki'}
```

```python
s = pd.Series(dct)
print(s)
```

```sh
    name       Asabeneh
    country     Finland
    city       Helsinki
    dtype: object
```

### Sabit Bir Pandas Serisi Oluşturma

```python
s = pd.Series(10, index = [1, 2, 3])
print(s)
```

```sh
    1    10
    2    10
    3    10
    dtype: int64
```

### Linspace Kullanarak Pandas Serisi Oluşturma

```python
s = pd.Series(np.linspace(5, 20, 10)) # linspace(başlangıç, bitiş, eleman_sayısı)
print(s)
```

```sh
    0     5.000000
    1     6.666667
    2     8.333333
    3    10.000000
    4    11.666667
    5    13.333333
    6    15.000000
    7    16.666667
    8    18.333333
    9    20.000000
    dtype: float64
```

## DataFrame'ler

Pandas DataFrame'leri farklı şekillerde oluşturulabilir.

### İç İçe Listelerden DataFrame Oluşturma

```python
data = [
    ['Asabeneh', 'Finland', 'Helsink'],
    ['David', 'UK', 'London'],
    ['John', 'Sweden', 'Stockholm']
]
df = pd.DataFrame(data, columns=['Names','Country','City'])
print(df)
```

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Names</th>
      <th>Country</th>
      <th>City</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Asabeneh</td>
      <td>Finland</td>
      <td>Helsink</td>
    </tr>
    <tr>
      <td>1</td>
      <td>David</td>
      <td>UK</td>
      <td>London</td>
    </tr>
    <tr>
      <td>2</td>
      <td>John</td>
      <td>Sweden</td>
      <td>Stockholm</td>
    </tr>
  </tbody>
</table>

### Sözlük Kullanarak DataFrame Oluşturma

```python
data = {'Name': ['Asabeneh', 'David', 'John'], 'Country':[
    'Finland', 'UK', 'Sweden'], 'City': ['Helsiki', 'London', 'Stockholm']}
df = pd.DataFrame(data)
print(df)
```

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Name</th>
      <th>Country</th>
      <th>City</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Asabeneh</td>
      <td>Finland</td>
      <td>Helsiki</td>
    </tr>
    <tr>
      <td>1</td>
      <td>David</td>
      <td>UK</td>
      <td>London</td>
    </tr>
    <tr>
      <td>2</td>
      <td>John</td>
      <td>Sweden</td>
      <td>Stockholm</td>
    </tr>
  </tbody>
</table>

### Sözlük Listesinden DataFrame Oluşturma

```python
data = [
    {'Name': 'Asabeneh', 'Country': 'Finland', 'City': 'Helsinki'},
    {'Name': 'David', 'Country': 'UK', 'City': 'London'},
    {'Name': 'John', 'Country': 'Sweden', 'City': 'Stockholm'}]
df = pd.DataFrame(data)
print(df)
```

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Name</th>
      <th>Country</th>
      <th>City</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Asabeneh</td>
      <td>Finland</td>
      <td>Helsinki</td>
    </tr>
    <tr>
      <td>1</td>
      <td>David</td>
      <td>UK</td>
      <td>London</td>
    </tr>
    <tr>
      <td>2</td>
      <td>John</td>
      <td>Sweden</td>
      <td>Stockholm</td>
    </tr>
  </tbody>
</table>

## Pandas Kullanarak CSV Dosyası Okuma

Bu örnekte ihtiyaç duyulan CSV dosyasını indirmek için konsol/komut satırı yeterlidir:

```sh
curl -O https://raw.githubusercontent.com/Asabeneh/30-Days-Of-Python/master/data/weight-height.csv
```

İndirilen dosyayı çalışma dizininize koyun.

```python
import pandas as pd

df = pd.read_csv('weight-height.csv')
print(df)
```

### Veri Keşfi

`head()` kullanarak yalnızca ilk 5 satırı okuyalım:

```python
print(df.head()) # beş satır verir; head() metoduna argüman göndererek satır sayısını artırabiliriz
```


<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Gender</th>
      <th>Height</th>
      <th>Weight</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Male</td>
      <td>73.847017</td>
      <td>241.893563</td>
    </tr>
    <tr>
      <td>1</td>
      <td>Male</td>
      <td>68.781904</td>
      <td>162.310473</td>
    </tr>
    <tr>
      <td>2</td>
      <td>Male</td>
      <td>74.110105</td>
      <td>212.740856</td>
    </tr>
    <tr>
      <td>3</td>
      <td>Male</td>
      <td>71.730978</td>
      <td>220.042470</td>
    </tr>
    <tr>
      <td>4</td>
      <td>Male</td>
      <td>69.881796</td>
      <td>206.349801</td>
    </tr>
  </tbody>
</table>

Ayrıca `tail()` metodunu kullanarak DataFrame'in son kayıtlarını da inceleyelim.

```python
print(df.tail()) # tail son beş satırı verir; tail metoduna argüman göndererek satır sayısını artırabiliriz
```

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Gender</th>
      <th>Height</th>
      <th>Weight</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>9995</td>
      <td>Female</td>
      <td>66.172652</td>
      <td>136.777454</td>
    </tr>
    <tr>
      <td>9996</td>
      <td>Female</td>
      <td>67.067155</td>
      <td>170.867906</td>
    </tr>
    <tr>
      <td>9997</td>
      <td>Female</td>
      <td>63.867992</td>
      <td>128.475319</td>
    </tr>
    <tr>
      <td>9998</td>
      <td>Female</td>
      <td>69.034243</td>
      <td>163.852461</td>
    </tr>
    <tr>
      <td>9999</td>
      <td>Female</td>
      <td>61.944246</td>
      <td>113.649103</td>
    </tr>
  </tbody>
</table>

Gördüğünüz gibi CSV dosyasında üç sütun bulunmaktadır: `Gender`, `Height` ve `Weight`. Eğer DataFrame çok geniş satırlara sahip olsaydı, tüm sütunları görmek zor olurdu. Bu nedenle sütunları öğrenmek için bir özellik/metot kullanmalıyız. Ayrıca satır sayısını da bilmiyoruz. `shape` özelliğini kullanalım.

```python
print(df.shape) # gördüğünüz gibi 10000 satır ve üç sütun
```

    (10000, 3)

`columns` kullanarak tüm sütunları alalım.

```python
print(df.columns)
```

    Index(['Gender', 'Height', 'Weight'], dtype='object')

Şimdi sütun anahtarını kullanarak belirli bir sütunu alalım:

```python
heights = df['Height'] # bu artık bir seridir (Series)
```

```python
print(heights)
```

```sh
    0       73.847017
    1       68.781904
    2       74.110105
    3       71.730978
    4       69.881796
              ...
    9995    66.172652
    9996    67.067155
    9997    63.867992
    9998    69.034243
    9999    61.944246
    Name: Height, Length: 10000, dtype: float64
```

```python
weights = df['Weight'] # bu artık bir seridir (Series)
```

```python
print(weights)
```

```sh
    0       241.893563
    1       162.310473
    2       212.740856
    3       220.042470
    4       206.349801
               ...
    9995    136.777454
    9996    170.867906
    9997    128.475319
    9998    163.852461
    9999    113.649103
    Name: Weight, Length: 10000, dtype: float64
```

```python
print(len(heights) == len(weights))
```

    True

`describe()` metodu, bir veri kümesinin tanımlayıcı istatistiksel değerlerini sağlar.

```python
print(heights.describe()) # boy verisi hakkında istatistiksel bilgi verir
```

```sh
    count    10000.000000
    mean        66.367560
    std          3.847528
    min         54.263133
    25%         63.505620
    50%         66.318070
    75%         69.174262
    max         78.998742
    Name: Height, dtype: float64
```

```python
print(weights.describe())
```

```sh
    count    10000.000000
    mean       161.440357
    std         32.108439
    min         64.700127
    25%        135.818051
    50%        161.212928
    75%        187.169525
    max        269.989699
    Name: Weight, dtype: float64
```

```python
print(df.describe())  # describe bir DataFrame'den de istatistiksel bilgi verebilir
```

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Height</th>
      <th>Weight</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>count</td>
      <td>10000.000000</td>
      <td>10000.000000</td>
    </tr>
    <tr>
      <td>mean</td>
      <td>66.367560</td>
      <td>161.440357</td>
    </tr>
    <tr>
      <td>std</td>
      <td>3.847528</td>
      <td>32.108439</td>
    </tr>
    <tr>
      <td>min</td>
      <td>54.263133</td>
      <td>64.700127</td>
    </tr>
    <tr>
      <td>25%</td>
      <td>63.505620</td>
      <td>135.818051</td>
    </tr>
    <tr>
      <td>50%</td>
      <td>66.318070</td>
      <td>161.212928</td>
    </tr>
    <tr>
      <td>75%</td>
      <td>69.174262</td>
      <td>187.169525</td>
    </tr>
    <tr>
      <td>max</td>
      <td>78.998742</td>
      <td>269.989699</td>
    </tr>
  </tbody>
</table>

`describe()` metoduna benzer şekilde, `info()` metodu da veri kümesi hakkında bilgi verir.

## Bir DataFrame'i Değiştirme

Bir DataFrame'i değiştirme:
    * Yeni bir DataFrame oluşturabiliriz,
    * Yeni bir sütun oluşturup bunu DataFrame'e ekleyebiliriz,
    * Bir DataFrame'den mevcut bir sütunu kaldırabiliriz,
    * Bir DataFrame'deki mevcut bir sütunu değiştirebiliriz,
    * DataFrame'deki sütun değerlerinin veri tipini değiştirebiliriz.

### Bir DataFrame Oluşturma

Her zaman olduğu gibi önce gerekli paketleri içe aktarırız. Şimdi gelmiş geçmiş en iyi iki dost olan Pandas ve NumPy'ı içe aktaralım.

```python
import pandas as pd
import numpy as np
data = [
    {"Name": "Asabeneh", "Country":"Finland","City":"Helsinki"},
    {"Name": "David", "Country":"UK","City":"London"},
    {"Name": "John", "Country":"Sweden","City":"Stockholm"}]
df = pd.DataFrame(data)
print(df)
```

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Name</th>
      <th>Country</th>
      <th>City</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Asabeneh</td>
      <td>Finland</td>
      <td>Helsinki</td>
    </tr>
    <tr>
      <td>1</td>
      <td>David</td>
      <td>UK</td>
      <td>London</td>
    </tr>
    <tr>
      <td>2</td>
      <td>John</td>
      <td>Sweden</td>
      <td>Stockholm</td>
    </tr>
  </tbody>
</table>

Bir DataFrame'e sütun eklemek, bir sözlüğe anahtar eklemeye benzer.

Öncelikle bir DataFrame oluşturmak için önceki örneği kullanalım. DataFrame'i oluşturduktan sonra sütunları ve sütun değerlerini değiştirmeye başlayacağız.

### Yeni Bir Sütun Ekleme

DataFrame'e bir kilo (`Weight`) sütunu ekleyelim:

```python
weights = [74, 78, 69]
df['Weight'] = weights
df
```

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Name</th>
      <th>Country</th>
      <th>City</th>
      <th>Weight</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Asabeneh</td>
      <td>Finland</td>
      <td>Helsinki</td>
      <td>74</td>
    </tr>
    <tr>
      <td>1</td>
      <td>David</td>
      <td>UK</td>
      <td>London</td>
      <td>78</td>
    </tr>
    <tr>
      <td>2</td>
      <td>John</td>
      <td>Sweden</td>
      <td>Stockholm</td>
      <td>69</td>
    </tr>
  </tbody>
</table>

DataFrame'e bir de boy (`Height`) sütunu ekleyelim:

```python
heights = [173, 175, 169]
df['Height'] = heights
print(df)
```

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Name</th>
      <th>Country</th>
      <th>City</th>
      <th>Weight</th>
      <th>Height</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Asabeneh</td>
      <td>Finland</td>
      <td>Helsinki</td>
      <td>74</td>
      <td>173</td>
    </tr>
    <tr>
      <td>1</td>
      <td>David</td>
      <td>UK</td>
      <td>London</td>
      <td>78</td>
      <td>175</td>
    </tr>
    <tr>
      <td>2</td>
      <td>John</td>
      <td>Sweden</td>
      <td>Stockholm</td>
      <td>69</td>
      <td>169</td>
    </tr>
  </tbody>
</table>

Yukarıdaki DataFrame'de görebileceğiniz gibi `Weight` ve `Height` olmak üzere yeni sütunlar ekledik. Şimdi kütle ve boy değerlerini kullanarak Vücut Kitle İndekslerini hesaplayıp `BMI` (Body Mass Index) adında ek bir sütun daha ekleyelim. BMI, kütlenin boyun karesine (metre cinsinden) bölünmesiyle bulunur - `Weight / (Height * Height)`.

Gördüğünüz gibi boy santimetre cinsindendir, bu yüzden onu metreye çevirmeliyiz. Boy sütununu değiştirelim.

### Sütun Değerlerini Değiştirme

```python
df['Height'] = df['Height'] * 0.01
df
```

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Name</th>
      <th>Country</th>
      <th>City</th>
      <th>Weight</th>
      <th>Height</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Asabeneh</td>
      <td>Finland</td>
      <td>Helsinki</td>
      <td>74</td>
      <td>1.73</td>
    </tr>
    <tr>
      <td>1</td>
      <td>David</td>
      <td>UK</td>
      <td>London</td>
      <td>78</td>
      <td>1.75</td>
    </tr>
    <tr>
      <td>2</td>
      <td>John</td>
      <td>Sweden</td>
      <td>Stockholm</td>
      <td>69</td>
      <td>1.69</td>
    </tr>
  </tbody>
</table>

```python
# Fonksiyon kullanmak kodumuzu temiz tutar, ancak fonksiyon olmadan da BMI hesaplayabilirsiniz
def calculate_bmi ():
    weights = df['Weight']
    heights = df['Height']
    bmi = []
    for w,h in zip(weights, heights):
        b = w/(h*h)
        bmi.append(b)
    return bmi

bmi = calculate_bmi()

```


```python
df['BMI'] = bmi
df
```

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Name</th>
      <th>Country</th>
      <th>City</th>
      <th>Weight</th>
      <th>Height</th>
      <th>BMI</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Asabeneh</td>
      <td>Finland</td>
      <td>Helsinki</td>
      <td>74</td>
      <td>1.73</td>
      <td>24.725183</td>
    </tr>
    <tr>
      <td>1</td>
      <td>David</td>
      <td>UK</td>
      <td>London</td>
      <td>78</td>
      <td>1.75</td>
      <td>25.469388</td>
    </tr>
    <tr>
      <td>2</td>
      <td>John</td>
      <td>Sweden</td>
      <td>Stockholm</td>
      <td>69</td>
      <td>1.69</td>
      <td>24.158818</td>
    </tr>
  </tbody>
</table>

### DataFrame Sütunlarını Biçimlendirme

DataFrame'deki `BMI` sütunu değerleri virgülden sonra çok sayıda anlamlı basamağa sahip ondalıklı (`float`) sayılardır. Bunu noktadan sonra tek bir anlamlı basamak olacak şekilde değiştirelim.

```python
df['BMI'] = round(df['BMI'], 1)
print(df)
```

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Name</th>
      <th>Country</th>
      <th>City</th>
      <th>Weight</th>
      <th>Height</th>
      <th>BMI</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Asabeneh</td>
      <td>Finland</td>
      <td>Helsinki</td>
      <td>74</td>
      <td>1.73</td>
      <td>24.7</td>
    </tr>
    <tr>
      <td>1</td>
      <td>David</td>
      <td>UK</td>
      <td>London</td>
      <td>78</td>
      <td>1.75</td>
      <td>25.5</td>
    </tr>
    <tr>
      <td>2</td>
      <td>John</td>
      <td>Sweden</td>
      <td>Stockholm</td>
      <td>69</td>
      <td>1.69</td>
      <td>24.2</td>
    </tr>
  </tbody>
</table>

DataFrame'deki bilgiler henüz tamamlanmamış görünüyor; doğum yılı (`Birth Year`) ve mevcut yıl (`Current Year`) sütunlarını ekleyelim.

```python
birth_year = ['1769', '1985', '1990']
current_year = pd.Series(2020, index=[0, 1,2])
df['Birth Year'] = birth_year
df['Current Year'] = current_year
df
```

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Name</th>
      <th>Country</th>
      <th>City</th>
      <th>Weight</th>
      <th>Height</th>
      <th>BMI</th>
      <th>Birth Year</th>
      <th>Current Year</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Asabeneh</td>
      <td>Finland</td>
      <td>Helsinki</td>
      <td>74</td>
      <td>1.73</td>
      <td>24.7</td>
      <td>1769</td>
      <td>2020</td>
    </tr>
    <tr>
      <td>1</td>
      <td>David</td>
      <td>UK</td>
      <td>London</td>
      <td>78</td>
      <td>1.75</td>
      <td>25.5</td>
      <td>1985</td>
      <td>2020</td>
    </tr>
    <tr>
      <td>2</td>
      <td>John</td>
      <td>Sweden</td>
      <td>Stockholm</td>
      <td>69</td>
      <td>1.69</td>
      <td>24.2</td>
      <td>1990</td>
      <td>2020</td>
    </tr>
  </tbody>
</table>

## Sütun Değerlerinin Veri Tiplerini Kontrol Etme

```python
print(df.Weight.dtype)
```

```sh
    dtype('int64')
```

```python
df['Birth Year'].dtype # karakter dizisi (string/object) verir, bunu sayıya dönüştürmeliyiz

```

```python
df['Birth Year'] = df['Birth Year'].astype('int')
print(df['Birth Year'].dtype) # şimdi veri tipini kontrol edelim
```

```sh
    dtype('int32')
```

Şimdi aynısını mevcut yıl için yapalım:

```python
df['Current Year'] = df['Current Year'].astype('int')
df['Current Year'].dtype
```

```sh
    dtype('int32')
```

Artık doğum yılı ve mevcut yıl sütun değerleri tam sayıdır. Yaşı hesaplayabiliriz.

```python
ages = df['Current Year'] - df['Birth Year']
ages
```

    0    251
    1     35
    2     30
    dtype: int32

```python
df['Ages'] = ages
print(df)
```

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Name</th>
      <th>Country</th>
      <th>City</th>
      <th>Weight</th>
      <th>Height</th>
      <th>BMI</th>
      <th>Birth Year</th>
      <th>Current Year</th>
      <th>Ages</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Asabeneh</td>
      <td>Finland</td>
      <td>Helsinki</td>
      <td>74</td>
      <td>1.73</td>
      <td>24.7</td>
      <td>1769</td>
      <td>2019</td>
      <td>250</td>
    </tr>
    <tr>
      <td>1</td>
      <td>David</td>
      <td>UK</td>
      <td>London</td>
      <td>78</td>
      <td>1.75</td>
      <td>25.5</td>
      <td>1985</td>
      <td>2019</td>
      <td>34</td>
    </tr>
    <tr>
      <td>2</td>
      <td>John</td>
      <td>Sweden</td>
      <td>Stockholm</td>
      <td>69</td>
      <td>1.69</td>
      <td>24.2</td>
      <td>1990</td>
      <td>2019</td>
      <td>29</td>
    </tr>
  </tbody>
</table>

İlk satırdaki kişi şimdiye kadar 251 yıl yaşamış görünüyor. Birinin bu kadar uzun yaşaması pek olası değildir. Ya bir yazım hatası vardır ya da veri uydurulmuştur. Bu nedenle bu veriyi aykırı değeri (outlier) dahil etmeden sütunun ortalamasıyla dolduralım.

mean = (35 + 30)/ 2

```python
mean = (35 + 30)/ 2
print('Mean: ',mean)	# neyin ne olduğunu bilmemiz için çıktıya biraz açıklama eklemek iyidir
```

```sh
   Mean:  32.5
```

### Boolean İndeksleme

```python
print(df[df['Ages'] > 120])
```

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Name</th>
      <th>Country</th>
      <th>City</th>
      <th>Weight</th>
      <th>Height</th>
      <th>BMI</th>
      <th>Birth Year</th>
      <th>Current Year</th>
      <th>Ages</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Asabeneh</td>
      <td>Finland</td>
      <td>Helsinki</td>
      <td>74</td>
      <td>1.73</td>
      <td>24.7</td>
      <td>1769</td>
      <td>2020</td>
      <td>251</td>
    </tr>
  </tbody>
</table>


```python
print(df[df['Ages'] < 120])
```

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Name</th>
      <th>Country</th>
      <th>City</th>
      <th>Weight</th>
      <th>Height</th>
      <th>BMI</th>
      <th>Birth Year</th>
      <th>Current Year</th>
      <th>Ages</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <td>David</td>
      <td>UK</td>
      <td>London</td>
      <td>78</td>
      <td>1.75</td>
      <td>25.5</td>
      <td>1985</td>
      <td>2020</td>
      <td>35</td>
    </tr>
    <tr>
      <td>2</td>
      <td>John</td>
      <td>Sweden</td>
      <td>Stockholm</td>
      <td>69</td>
      <td>1.69</td>
      <td>24.2</td>
      <td>1990</td>
      <td>2020</td>
      <td>30</td>
    </tr>
  </tbody>
</table>

## Egzersizler: 25. Gün

1. `data` dizinindeki `hacker_news.csv` dosyasını okuyun
1. İlk beş satırı alın
1. Son beş satırı alın
1. `title` sütununu Pandas serisi olarak alın
1. Satır ve sütun sayısını bulun
    - İçinde `python` geçen başlıkları filtreleyin
    - İçinde `JavaScript` geçen başlıkları filtreleyin
    - Veriyi keşfedin ve anlamlandırın

🎉 TEBRİKLER! 🎉

[<< 24. Gün](../24_Day_Statistics/24_statistics.md) | [26. Gün >>](../26_Day_Python_web/26_python_web.md)
