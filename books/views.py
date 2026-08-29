from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout


from .models import Book


def book_list(request):
    books = Book.objects.all()

    return render(
        request,
        "books/book_list.html",
        {"books": books}
    )


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]
        password = request.POST["password"]

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        login(request, user)

        return redirect("book_list")

    return render(request, "books/register.html")


def user_login(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("book_list")

        return render(
            request,
            "books/login.html",
            {"error": "Username və ya şifrə yanlışdır."}
        )

    return render(request, "books/login.html")


def user_logout(request):
    logout(request)
    return redirect("book_list")
