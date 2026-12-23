from django.urls import path
from . import views

urlpatterns = [
    path('manage-events/', views.manage_events, name='manage_events'),
    path(
        'manage-events/<int:event_id>/status/',
        views.update_event_status,
        name='update_event_status',
    ),
]