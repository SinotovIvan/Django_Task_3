from django.contrib import admin
from .models import Client, Car, Sale

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'last_name', 'phone_number', 'date_of_birth')
    search_fields = ('name', 'last_name', 'phone_number')
    list_filter = ('date_of_birth',)
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'last_name', 'middle_name')
        }),
        ('Контактные данные', {
            'fields': ('phone_number', 'date_of_birth')
        }),
    )

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('model', 'year', 'price', 'color', 'fuel_type', 'body_type')
    list_filter = ('year', 'fuel_type', 'body_type', 'gearbox', 'drive_unit')
    search_fields = ('model', 'color')
    readonly_fields = ('display_image',)
    fieldsets = (
        ('Основная информация', {
            'fields': ('model', 'year', 'color', 'price', 'image', 'display_image')
        }),
        ('Технические характеристики', {
            'fields': ('mileage', 'volume', 'body_type', 'drive_unit', 'gearbox', 'fuel_type')
        }),
    )

    def display_image(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" width="200" height="150" />'
        return "Нет изображения"
    display_image.allow_tags = True
    display_image.short_description = 'Текущее изображение'

@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ('car', 'client', 'created_at')
    list_filter = ('created_at', 'car__model')
    search_fields = ('client__name', 'client__last_name', 'car__model')
    date_hierarchy = 'created_at'
    
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "car":
            # Исключаем автомобили, которые уже проданы
            sold_car_ids = Sale.objects.values_list('car_id', flat=True)
            kwargs["queryset"] = Car.objects.exclude(id__in=sold_car_ids)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)