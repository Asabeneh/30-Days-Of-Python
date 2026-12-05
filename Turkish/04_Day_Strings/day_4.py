# Tek satırlık yorum
letter = 'P'                # Bir string tek bir karakterden veya bir metin bütününden oluşabilir
print(letter)               # P
print(len(letter))          # 1
greeting = 'Hello, World!'  # String tek veya çift tırnak olabilir, "Hello, World!"
print(greeting)             # Hello, World!
print(len(greeting))        # 13
sentence = "I hope you are enjoying 30 days of python challenge"
print(sentence)

# Çok satırlı String
multiline_string = '''I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python.'''
print(multiline_string)
# Aynı işlemi yapmanın başka bir yolu
multiline_string = """I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python."""
print(multiline_string)

# String Birleştirme (Concatenation)
first_name = 'Asabeneh'
last_name = 'Yetayeh'
space = ' '
full_name = first_name + space + last_name
print(full_name)  # Asabeneh Yetayeh
# len() yerleşik fonksiyonu ile bir stringin uzunluğunu kontrol etme
print(len(first_name))  # 8
print(len(last_name))   # 7
print(len(first_name) > len(last_name))  # True
print(len(full_name))  # 16

# Karakterleri Paketinden Çıkarma (Unpacking)
language = 'Python'
a, b, c, d, e, f = language  # dizilimdeki karakterleri değişkenlere açma
print(a)  # P
print(b)  # y
print(c)  # t
print(d)  # h
print(e)  # o
print(f)  # n

# İndeks ile stringlerdeki karakterlere erişme
language = 'Python'
first_letter = language[0]
print(first_letter)  # P
second_letter = language[1]
print(second_letter)  # y
last_index = len(language) - 1
last_letter = language[last_index]
print(last_letter)  # n

# Sağ uçtan başlamak istersek negatif indeksleme kullanabiliriz. -1 son indekstir
language = 'Python'
last_letter = language[-1]
print(last_letter)  # n
second_last = language[-2]
print(second_last)  # o

# Dilimleme (Slicing)

language = 'Python'
# 0. indeksten başlar ve 3'e kadar gider ama 3 dahil değildir
first_three = language[0:3]
last_three = language[3:6]
print(last_three)  # hon
# Başka bir yol
last_three = language[-3:]
print(last_three)   # hon
last_three = language[3:]
print(last_three)   # hon

# Python stringlerini bölerken karakter atlama
language = 'Python'
pto = language[0:6:2]
print(pto)  # Pto

# Kaçış dizisi (Escape sequence)
print('I hope every one enjoying the python challenge.\nDo you ?')  # satır sonu
print('Days\tTopics\tExercises')
print('Day 1\t3\t5')
print('Day 2\t3\t5')
print('Day 3\t3\t5')
print('Day 4\t3\t5')
print('This is a back slash  symbol (\\)')  # Ters eğik çizgi yazmak için
print('In every programming language it starts with \"Hello, World!\"')

# String Metotları
# capitalize(): Stringin ilk karakterini büyük harfe çevirir

challenge = 'thirty days of python'
print(challenge.capitalize())  # 'Thirty days of python'

# count(): alt dizinin stringde kaç kez geçtiğini döndürür, count(substring, start=.., end=..)

challenge = 'thirty days of python'
print(challenge.count('y'))  # 3
print(challenge.count('y', 7, 14))  # 1
print(challenge.count('th'))  # 2

# endswith(): Bir stringin belirtilen son ek ile bitip bitmediğini kontrol eder

challenge = 'thirty days of python'
print(challenge.endswith('on'))   # True
print(challenge.endswith('tion'))  # False

# expandtabs(): Sekme karakterini boşluklarla değiştirir, varsayılan sekme boyutu 8'dir. Sekme boyutu argümanı alır

challenge = 'thirty\tdays\tof\tpython'
print(challenge.expandtabs())   # 'thirty  days    of      python'
print(challenge.expandtabs(10))  # 'thirty    days      of        python'

# find(): Alt dizinin ilk geçtiği yerin indeksini döndürür

challenge = 'thirty days of python'
print(challenge.find('y'))  # 5
print(challenge.find('th'))  # 0

# format(): stringi daha güzel bir çıktıya biçimlendirir
first_name = 'Asabeneh'
last_name = 'Yetayeh'
job = 'teacher'
country = 'Finland'
sentence = 'I am {} {}. I am a {}. I live in {}.'.format(
    first_name, last_name, job, country)
print(sentence)  # I am Asabeneh Yetayeh. I am a teacher. I live in Finland.

radius = 10
pi = 3.14
area = pi  # radius ## 2
result = 'The area of circle with {} is {}'.format(str(radius), str(area))
print(result)  # The area of circle with 10 is 314.0

# index(): Alt dizinin indeksini döndürür
challenge = 'thirty days of python'
print(challenge.find('y'))  # 5
print(challenge.find('th'))  # 0

# isalnum(): Alfanümerik karakter kontrolü yapar

challenge = 'ThirtyDaysPython'
print(challenge.isalnum())  # True

challenge = '30DaysPython'
print(challenge.isalnum())  # True

challenge = 'thirty days of python'
print(challenge.isalnum())  # False

challenge = 'thirty days of python 2019'
print(challenge.isalnum())  # False

# isalpha(): Tüm karakterlerin alfabe harfi olup olmadığını kontrol eder

challenge = 'thirty days of python'
print(challenge.isalpha())  # False
num = '123'
print(num.isalpha())      # False

# isdecimal(): Ondalık karakterleri kontrol eder

challenge = 'thirty days of python'
print(challenge.find('y'))  # 5
print(challenge.find('th'))  # 0

# isdigit(): Rakam karakterlerini kontrol eder

challenge = 'Thirty'
print(challenge.isdigit())  # False
challenge = '30'
print(challenge.isdigit())   # True

# isdecimal(): Ondalık karakterleri kontrol eder

num = '10'
print(num.isdecimal())  # True
num = '10.5'
print(num.isdecimal())  # False


# isidentifier(): Geçerli tanımlayıcı kontrolü yapar; yani bir stringin geçerli bir değişken adı olup olmadığını denetler

challenge = '30DaysOfPython'
print(challenge.isidentifier())  # False, çünkü bir sayı ile başlıyor
challenge = 'thirty_days_of_python'
print(challenge.isidentifier())  # True


# islower(): Bir stringdeki tüm harflerin küçük harf olup olmadığını kontrol eder

challenge = 'thirty days of python'
print(challenge.islower())  # True
challenge = 'Thirty days of python'
print(challenge.islower())  # False

# isupper(): Tüm karakterlerin büyük harf olup olmadığını döndürür

challenge = 'thirty days of python'
print(challenge.isupper())  # False
challenge = 'THIRTY DAYS OF PYTHON'
print(challenge.isupper())  # True


# isnumeric(): Sayısal karakterleri kontrol eder

num = '10'
print(num.isnumeric())      # True
print('ten'.isnumeric())    # False

# join(): Birleştirilmiş bir string döndürür

web_tech = ['HTML', 'CSS', 'JavaScript', 'React']
result = '#, '.join(web_tech)
print(result)  # 'HTML#, CSS#, JavaScript#, React'

# strip(): Hem baştaki hem de sondaki karakterleri kaldırır

challenge = ' thirty days of python '
print(challenge.strip('y'))

# replace(): İçerideki alt diziyi değiştirir

challenge = 'thirty days of python'
print(challenge.replace('python', 'coding'))  # 'thirty days of coding'

# split(): Stringi soldan böler

challenge = 'thirty days of python'
print(challenge.split())  # ['thirty', 'days', 'of', 'python']

# title(): Başlık düzeninde bir string döndürür

challenge = 'thirty days of python'
print(challenge.title())  # Thirty Days Of Python

# swapcase(): Büyük harfleri küçük, küçük harfleri büyük harfe çevirir

challenge = 'thirty days of python'
print(challenge.swapcase())   # THIRTY DAYS OF PYTHON
challenge = 'Thirty Days Of Python'
print(challenge.swapcase())  # tHIRTY dAYS oF pYTHON

# startswith(): Stringin belirtilen string ile başlayıp başlamadığını kontrol eder

challenge = 'thirty days of python'
print(challenge.startswith('thirty'))  # True
challenge = '30 days of python'
print(challenge.startswith('thirty'))  # False
