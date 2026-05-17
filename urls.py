from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def intex(request):
return HttpResponse("Привет! Это главная страница Проекта"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include('logistic.urls')), 
    path('', index),

]


