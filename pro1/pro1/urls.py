"""
URL configuration for pro1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path , include
from . import views
from django.conf import settings # to access MEDIA_URL and MEDIA_ROOT
from django.conf.urls.static import static  # to serve media files during development
urlpatterns = [
    path('admin/', admin.site.urls),
    path('' , views.home  , name='home'), 
    path('about/' , views.about  , name='about'),
    path('contact/' , views.contact  , name='contact'),
    path('pro/' , include('pro.urls')),
    path("__reload__/", include("django_browser_reload.urls")),
   
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)  # this is used to serve media files during development

""" here we have defined three paths and mapped them to their respective view functions 
    by which when a user visits the URL, the corresponding view function will be executed
    and the appropriate response will be sent back to the user.
"""
