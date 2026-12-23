from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import F
from events.models import Event
from .models import Booking

@login_required(login_url='loginurl')
def create_booking(request, event_id):
    event = get_object_or_404(
        Event,
        id=event_id,
        status='approved'
    )

    if request.method == 'POST':
        try:
            tickets = int(request.POST.get('number_of_tickets'))

            if tickets <= 0:
                raise ValueError

        except (ValueError, TypeError):
            messages.error(request, 'Enter a valid number of tickets.')
            return redirect('event_list')

        updated = Event.objects.filter(
            id=event.id,
            available_seats__gte=tickets
        ).update(
            available_seats=F('available_seats') - tickets
        )

        if updated:
            Booking.objects.create(
                customer=request.user,
                event=event,
                number_of_tickets=tickets,
                total_amount=event.price * tickets,
                status='confirmed'
            )
            messages.success(request, 'Booking successful!')
            return redirect('my_bookings')

        messages.error(request, 'Not enough seats available.')

    return render(request, 'bookings/create_booking.html', {
        'event': event
    })

@login_required(login_url='loginurl')
def my_bookings(request):
    bookings = Booking.objects.filter(
        customer=request.user
    ).order_by('-booking_date')

    return render(request, 'bookings/my_bookings.html', {
        'bookings': bookings
    })
