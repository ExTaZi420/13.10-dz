from django.shortcuts import render, HttpResponse
import re
def index(request):
    text = "Привет, мир!"
    result = re.search("мир", text)
    print(result.group())


    text1 = "кот, кит, кнут, катер, "
    result = re.findall("к.т", text1)
    print(result)  # ['кот', 'кит']


    text3 = "Мой номер: 123-45-67"
    result = re.findall("\d\d\d-\d\d-\d\d", text3)
    print(result)  # ['123-45-67']


    text4 = "кот, собака, кит, попугай, кобра"
    result = re.findall("к...", text4)
    print("Слова на 'к':", result)


    text5 = "Мне 25 лет, у меня 3 кота и 100 друзей"
    result = re.findall("\d+", text5)
    print("Числа:", result)


    text6 = "Пиши на email: vasya@mail.ru или petya@gmail.com"
    result = re.findall("\w+@\w+\.\w+", text6)
    print("Email:", result)


    text7 = "Звоните: 8-915-123-45-67 или 495-123-45-67 Или: +7(915)123-45-67"

    phones = re.findall("[\d\-+()]+", text7)
    print("Телефоны:", phones)



    return HttpResponse()
