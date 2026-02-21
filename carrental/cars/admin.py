from django.contrib import admin
from .models import Car, Category, Review


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'icon']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ['name', 'brand', 'model', 'year', 'category', 'price_per_day', 'is_available', 'is_featured']
    list_filter = ['category', 'is_available', 'is_featured', 'transmission', 'fuel']
    list_editable = ['is_available', 'is_featured', 'price_per_day']
    search_fields = ['name', 'brand', 'model']


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['car', 'user', 'rating', 'created_at']
    list_filter = ['rating']
