from django.contrib.auth.models import User
from django.db import transaction
from django.http import HttpRequest, HttpResponse, HttpResponseRedirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import UserCreationForm, BaseUserCreationForm
from django.views.generic import FormView
from django.shortcuts import render, redirect

# Create your views here.
def home_page(request: HttpRequest) -> HttpResponse:
    return render(request, 'BlackjackApp/home_page.html')

class UserLogout(LogoutView):
    next_page = 'home_page'

class UserLogin(LoginView):
    template_name = 'BlackjackApp/login_page.html'
    next_page = 'home_page'

    def form_invalid(self, form):
        messages.warning(self.request, 'Invalid username or password.')
        return super().form_invalid(form)

class UserRegister(FormView):
    template_name = 'BlackjackApp/register_page.html'
    form_class = UserCreationForm
    success_url = 'home_page'

    @staticmethod
    def create_user(form: UserCreationForm) -> User:
        user: User = form.save(commit=False)
        user.username = user.username.lower()
        user.save()
        return user

    @transaction.atomic
    def form_valid(self, form: UserCreationForm) -> HttpResponse:
        user: User = self.create_user(form)
        login(self.request, user)
        return super().form_valid(form)