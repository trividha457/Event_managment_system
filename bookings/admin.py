from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'customer',
        'event',
        'number_of_tickets',
        'total_amount',
        'status',
        'booking_date',
    )

    list_filter = ('status', 'booking_date')
    search_fields = ('customer__username', 'event__name')