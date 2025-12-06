from django.contrib import admin
from.models import Publisher, Author

# Регистрация моделей
admin.site.register(Publisher)
admin.site.register(Author)