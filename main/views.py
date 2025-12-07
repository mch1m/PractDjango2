from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import UserRegisterForm


def index(request):
    return render(request, 'index.html')


def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():# Если форма прошла валидацию, создаем нового пользователя

            user = form.save()

            messages.success(request, 'Вы успешно зарегистрировались!')
            return redirect('login')
        else:
            messages.error(request, 'Пожалуйста, введите коректные данные')
    else:
        form = UserRegisterForm()

    return render(request, 'registration/register.html', {'form': form})


def password_reset_success(request, user_id):
    user = User.objects.get(id=user_id)
    password = user.password
    return render(request, 'password_reset_success.html', {'password': password})





# Create your views here.
