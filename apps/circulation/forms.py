
from django import forms
from apps.circulation.models import Circulation, Reservation
from apps.books.models import Book


class CirculationForm(forms.ModelForm):
    class Meta:
        model = Circulation
        fields = ['member', 'book', 'due_date']
        widgets = {'due_date': forms.DateInput(attrs={'type': 'date'})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['book'].queryset = Book.objects.filter(available_copies__gt=0)


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ['member', 'book']
