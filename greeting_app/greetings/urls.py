from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),  # ← ДОБАВЬ ЭТУ СТРОЧКУ!
    path('', views.home, name='home'),
]