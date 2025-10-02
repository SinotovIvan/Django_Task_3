from django.http import Http404
from django.shortcuts import render
from django.db.models import Count
from .models import Car, Sale

def cars_list_view(request):
    # Получаем все автомобили, отсортированные по модели
    cars = Car.objects.all().order_by('model')
    
    template_name = 'main/list.html'
    context = {
        'cars': cars
    }
    return render(request, template_name, context)

def car_details_view(request, car_id):
    try:
        # Получаем автомобиль по ID или выбрасываем 404
        car = Car.objects.get(id=car_id)
    except Car.DoesNotExist:
        raise Http404('Автомобиль не найден')
    
    template_name = 'main/details.html'
    context = {
        'car': car
    }
    return render(request, template_name, context)

def sales_by_car(request, car_id):
    try:
        # Получаем автомобиль и связанные продажи
        car = Car.objects.get(id=car_id)
        sales = Sale.objects.filter(car=car).select_related('client').order_by('-created_at')
        
        template_name = 'main/sales.html'
        context = {
            'car': car,
            'sales': sales
        }
        return render(request, template_name, context)
    except Car.DoesNotExist:
        raise Http404('Автомобиль не найден')
