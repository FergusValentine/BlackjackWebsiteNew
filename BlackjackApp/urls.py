from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page, name='home_page'),

    path('login/', views.UserLogin.as_view(), name='login_page'),
    path('logout/', views.UserLogout.as_view(), name='logout'),
    path('register/', views.UserRegister.as_view(), name='register_page'),
]