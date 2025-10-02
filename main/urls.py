from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.cars_list_view, name='cars_list'),
    path('<int:car_id>/', views.car_details_view, name='car_details'),
    path('<int:car_id>/sales/', views.sales_by_car, name='sales_by_car'),
]