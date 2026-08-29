from django.urls import path
from .views import book_list, register, user_login, user_logout


urlpatterns = [
    path("", book_list, name="book_list"),
    path("register/", register, name="register"),
    path("login/", user_login, name="login"),
    path("logout/", user_logout, name="logout"),
]