from django import forms
from events.models import Event

class EventForm(forms.ModelForm):

    class Meta:
        model = Event

        fields = [
            'name',
            'description',
            'category',
            'poster',
            'date',
            'location',
            'price',
            'total_seats',
        ]

        widgets = {
            'date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'}
            ),
        }