# Python'da Değişkenler

first_name = 'Asabeneh'
last_name = 'Yetayeh'
country = 'Finland'
city = 'Helsinki'
age = 250
is_married = True
skills = ['HTML', 'CSS', 'JS', 'React', 'Python']
person_info = {
    'firstname': 'Asabeneh',
    'lastname': 'Yetayeh',
    'country': 'Finland',
    'city': 'Helsinki'
}

# Değişkenlerde saklanan değerleri yazdırma

print('Ad:', first_name)
print('Ad uzunluğu:', len(first_name))
print('Soyad:', last_name)
print('Soyad uzunluğu:', len(last_name))
print('Ülke:', country)
print('Şehir:', city)
print('Yaş:', age)
print('Evli mi:', is_married)
print('Yetenekler:', skills)
print('Kişi bilgileri:', person_info)

# Tek satırda birden fazla değişken tanımlama

first_name, last_name, country, age, is_married = 'Asabeneh', 'Yetayeh', 'Helsinki', 250, True

print(first_name, last_name, country, age, is_married)
print('Ad:', first_name)
print('Soyad:', last_name)
print('Ülke:', country)
print('Yaş:', age)
print('Evli mi:', is_married)
