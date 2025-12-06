from django.urls import path
from .views import main_page,contacts_page,about_page

# path(ссылка, view, name=короткое_название_ссылки)

urlpatterns = [
    path("", main_page, name="main_page"),
    path("contacts/", contacts_page, name="contacts_page"),
    path("about/",about_page, name="about_page"),
]