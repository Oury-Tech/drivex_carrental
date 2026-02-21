from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Car, Category, Review
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse


def home(request):
    featured_cars = Car.objects.filter(is_featured=True, is_available=True)[:6]
    categories = Category.objects.all()
    total_cars = Car.objects.filter(is_available=True).count()
    return render(request, 'home.html', {
        'featured_cars': featured_cars,
        'categories': categories,
        'total_cars': total_cars,
    })


def car_list(request):
    cars = Car.objects.filter(is_available=True)
    categories = Category.objects.all()

    # Filters
    category_slug = request.GET.get('category')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    transmission = request.GET.get('transmission')
    fuel = request.GET.get('fuel')
    seats = request.GET.get('seats')
    search = request.GET.get('search')

    if category_slug:
        cars = cars.filter(category__slug=category_slug)
    if min_price:
        cars = cars.filter(price_per_day__gte=min_price)
    if max_price:
        cars = cars.filter(price_per_day__lte=max_price)
    if transmission:
        cars = cars.filter(transmission=transmission)
    if fuel:
        cars = cars.filter(fuel=fuel)
    if seats:
        cars = cars.filter(seats__gte=seats)
    if search:
        cars = cars.filter(
            Q(name__icontains=search) |
            Q(brand__icontains=search) |
            Q(model__icontains=search)
        )

    return render(request, 'cars/car_list.html', {
        'cars': cars,
        'categories': categories,
        'current_filters': request.GET,
    })


def car_detail(request, pk):
    car = get_object_or_404(Car, pk=pk)
    similar_cars = Car.objects.filter(
        category=car.category, is_available=True
    ).exclude(pk=pk)[:3]
    user_review = None
    if request.user.is_authenticated:
        user_review = Review.objects.filter(car=car, user=request.user).first()

    if request.method == 'POST' and request.user.is_authenticated:
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')
        if rating and comment:
            Review.objects.update_or_create(
                car=car, user=request.user,
                defaults={'rating': int(rating), 'comment': comment}
            )
            messages.success(request, 'Votre avis a été enregistré !')

    return render(request, 'cars/car_detail.html', {
        'car': car,
        'similar_cars': similar_cars,
        'user_review': user_review,
    })
