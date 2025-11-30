from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),  # ← админка
    path('', views.home, name='home'),  # ← твоя главная страница
]