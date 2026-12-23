from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from events.models import Event

from .forms import EventForm

@login_required(login_url='loginurl')
def create_event(request):

    if request.user.role != 'organizer':
        return redirect('loginurl')

    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES)

        if form.is_valid():
            event = form.save(commit=False)
            event.organizer = request.user
            event.available_seats = event.total_seats
            event.status = 'pending'
            event.save()

            messages.success(request, 'Event created successfully!')
            return redirect('create_event')

    else:
        form = EventForm()

    return render(request, 'organizer/create_event.html', {'form': form})


@login_required(login_url='loginurl')
def organizer_dashboard(request):

    if request.user.role != 'organizer':
        return redirect('loginurl')

    events = Event.objects.filter(organizer=request.user)

    return render(request, 'organizer/dashboard.html', {
        'events': events
    })
