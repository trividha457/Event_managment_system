from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from events.models import Event
from bookings.models import Booking

@login_required(login_url='loginurl')
def customer_dashboard(request):

    if request.user.role != 'customer':
        return redirect('loginurl')

    events = Event.objects.filter(
        status='approved'
    ).order_by('date')[:5]

    bookings = Booking.objects.filter(
        customer=request.user
    ).order_by('-booking_date')

    total_bookings = bookings.count()

    context = {
        'events': events,
        'bookings': bookings[:5],
        'total_bookings': total_bookings,
    }

    return render(
        request,
        'customer/dashboard.html',
        context
    )