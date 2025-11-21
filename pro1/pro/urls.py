from django.urls import path
from . import views

# Create your URL patterns here.
#localhost:8000/pro/  this url will be mapped from pro1/pro1/urls.py 
urlpatterns = [
    path('', views.project1_home , name='project1_home'), # localhost:8000/pro
    path('chai/<int:chai_id>/', views.chai_details, name='chai_details'), # localhost:8000/pro/chai/1/
    path('stores/' , views.chai_store_view , name='chai_store'), # localhost:8000/pro/stores/
]