from django.shortcuts import render, HttpResponse

# View в Django - это функция, которая принимает аргумент request
# и возвращает либо вызов функции render() либо HttpResponse().
# Оно также может возвращать другие вещи, но об этом позже.

# request - обьект с запросом. Внутри хранится информация о запросе:
# Страна, айпи адрес, ОС и т.д.

 # Для отображения HTML-страниц используется функция render
# return render(request, 'название_файла.html', {})

def main_page(request):
    return render (request, 'index.html', {})

def contacts_page(quest):
    return HttpResponse("<h1>Мой номер телефона: +996 509 79 79 08 </h1>")

def about_page(request):
    import random

    names = ["Adilet", "Beka", "Ali"]
    random_number = random.randint(1,100)

    context = {
        'names': names,
        'random_number': random_number,
        'is_even': random_number % 2 == 0
    }

    return render (request, 'about_page.html', context)