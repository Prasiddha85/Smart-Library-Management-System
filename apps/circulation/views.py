from django.shortcuts import redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DeleteView
from django.db import transaction
from django.db.models import F
from django.core.exceptions import ValidationError
from apps.accounts.mixins import LibrarianRequiredMixin
from apps.circulation.models import Circulation, Reservation, Status
from apps.circulation.forms import CirculationForm, ReservationForm
from apps.books.models import Book
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required


class CirculationListView(LibrarianRequiredMixin, ListView):
    model = Circulation
    template_name = 'circulation/circulation.html'
    context_object_name = 'circulations'
    ordering = ['-issued_at']


class CirculationCreateView(LibrarianRequiredMixin, CreateView):
    model = Circulation
    form_class = CirculationForm
    template_name = "circulation/create.html"
    success_url = reverse_lazy("circulation-list")

    def form_valid(self, form):
        book = form.cleaned_data['book'] #Gets the selected book

        if book.available_copies <= 0:
            form.add_error('book', 'No copies of this book are available.')
            return self.form_invalid(form)

        circulation = form.save(commit=False)
        circulation.issued_by = self.request.user
        circulation.save()

        book.available_copies -= 1
        book.save()

        return super().form_valid(form)


class CirculationDeleteView(LibrarianRequiredMixin, DeleteView):
    model = Circulation
    template_name = "circulation/delete.html"
    success_url = reverse_lazy("circulation-list")

    def form_valid(self, form):
        circulation = self.object

        if circulation.status == Status.ISSUED:
            book = circulation.book
            book.available_copies += 1
            book.save()

        return super().form_valid(form)


@login_required(login_url='/smart-library/accounts/login/')
def return_book(request, pk): 
    if request.method == "POST": 
        circulation = get_object_or_404(Circulation, pk=pk) #This searches the Circulation model for the record with primary key.

        if circulation.status == Status.ISSUED:
            circulation.status = Status.RETURNED
            circulation.returned_at = __import__(
                "django.utils.timezone", fromlist=["now"]
            ).now()
            circulation.save()
        
            book = circulation.book
            book.available_copies += 1
            book.save()

    return redirect("circulation-list")




class ReservationListView(LibrarianRequiredMixin, ListView):
    model = Reservation
    template_name = 'circulation/reservation.html'
    context_object_name = 'reservations'
    ordering = ['-reserved_at']


class ReservationCreateView(LibrarianRequiredMixin, CreateView):
    model = Reservation
    form_class = ReservationForm
    template_name = 'circulation/reservation_create.html'
    success_url = reverse_lazy('reservation-list')


class ReservationDeleteView(LibrarianRequiredMixin, DeleteView):
    model = Reservation
    template_name = 'circulation/reservation_delete.html'
    success_url = reverse_lazy('reservation-list')




class MyBorrowedBooksView(LoginRequiredMixin, ListView):
    model = Circulation
    template_name = 'circulation/my_borrowed_books.html'
    context_object_name = 'circulations'
    login_url = '/smart-library/accounts/login/'

    def get_queryset(self):
        return Circulation.objects.filter(member=self.request.user).select_related('book')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['my_reservations'] = Reservation.objects.filter(member=self.request.user).select_related('book')
        return context