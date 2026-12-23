from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from events.models import Event

@login_required(login_url='signinurl')
def manage_events(request):

    if not request.user.is_superuser and request.user.role != 'admin':
        return redirect('signinurl')

    events = Event.objects.all().order_by('-created_at')

    return render(request, 'admin_panel/manage_events.html', {
        'events': events,
        'total_events': events.count(),
        'pending_events': events.filter(status='pending').count(),
        'approved_events': events.filter(status='approved').count(),
        'rejected_events': events.filter(status='rejected').count(),
    })

@login_required(login_url='signinurl')
@require_POST
def update_event_status(request, event_id):

    if not request.user.is_superuser and request.user.role != 'admin':
        return redirect('signinurl')

    event = get_object_or_404(Event, id=event_id)

    status = request.POST.get('status')

    if status in ['approved', 'rejected']:
        event.status = status
        event.save()

    return redirect('manage_events')
