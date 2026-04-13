"""app URL Configuration"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # add route from todo Application
    path('', include('todo.urls')),
]
