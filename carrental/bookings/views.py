from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import datetime
from .models import Booking
from cars.models import Car
from decimal import Decimal


@login_required
def booking_create(request, car_pk):
    car = get_object_or_404(Car, pk=car_pk, is_available=True)

    if request.method == 'POST':
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')
        pickup = request.POST.get('pickup_location', 'Agence principale')
        dropoff = request.POST.get('dropoff_location', 'Agence principale')
        insurance = request.POST.get('insurance') == 'on'
        gps = request.POST.get('gps') == 'on'
        child_seat = request.POST.get('child_seat') == 'on'
        notes = request.POST.get('notes', '')

        try:
            start = datetime.strptime(start_date, '%Y-%m-%d').date()
            end = datetime.strptime(end_date, '%Y-%m-%d').date()

            if end <= start:
                messages.error(request, 'La date de fin doit être après la date de début.')
                return render(request, 'bookings/booking_form.html', {'car': car})

            # Check availability
            conflicts = Booking.objects.filter(
                car=car,
                status__in=['pending', 'confirmed', 'active'],
                start_date__lt=end,
                end_date__gt=start,
            )
            if conflicts.exists():
                messages.error(request, 'Ce véhicule n\'est pas disponible pour ces dates.')
                return render(request, 'bookings/booking_form.html', {'car': car})

            booking = Booking(
                user=request.user,
                car=car,
                start_date=start,
                end_date=end,
                pickup_location=pickup,
                dropoff_location=dropoff,
                insurance=insurance,
                gps=gps,
                child_seat=child_seat,
                notes=notes,
            )
            booking.total_price = booking.calculate_total()
            booking.save()

            messages.success(request, f'Réservation #{booking.pk} créée avec succès !')
            return redirect('bookings:detail', pk=booking.pk)

        except ValueError:
            messages.error(request, 'Format de date invalide.')

    return render(request, 'bookings/booking_form.html', {'car': car})


@login_required
def booking_detail(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    return render(request, 'bookings/booking_detail.html', {'booking': booking})


@login_required
def booking_list(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'bookings/booking_list.html', {'bookings': bookings})


@login_required
def booking_cancel(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    if booking.status in ['pending', 'confirmed']:
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, 'Réservation annulée.')
    else:
        messages.error(request, 'Cette réservation ne peut pas être annulée.')
    return redirect('bookings:list')
