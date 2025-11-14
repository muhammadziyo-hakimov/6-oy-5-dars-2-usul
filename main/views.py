from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import RegistrationForm, LoginForm
from django.contrib.auth.decorators import login_required

@login_required
def home(r):
    return render(r, 'index.html')


def reg_view(r):

    if r.method == "POST":
        data = RegistrationForm(data=r.POST)
        if data.is_valid():
            data.save()
        else:
            messages.error(r, data.errors)
            return render(r, 'reg.html')

        return redirect('login')

        

    return render(r, 'reg.html')


def login_view(r):
    if r.method == "POST":
        form = LoginForm(data=r.POST)
        if form.is_valid():

            user = authenticate(r, username=form.cleaned_data.get('username'), password=form.cleaned_data.get('password'))
            if user:
                login(r, user)
                return redirect('home')
            else:
                messages.error(r, "Something wrong!")

    return render(r, 'login.html')


@login_required
def logout_view(r):
    logout(r)
    
    return redirect('login')