
from django.contrib import admin
from apps.circulation.models import Circulation, Reservation


@admin.register(Circulation)
class CirculationAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'member',
        'book',
        'issued_by',
        'issued_at',
        'due_date',
        'returned_at',
        'status',
        'renewal_count',
    )

    list_filter = ('status', 'issued_at', 'due_date')
    search_fields = ('member__username', 'book__title', 'issued_by__username')
    ordering = ('-issued_at',)


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'member',
        'book',
        'reserved_at',
    )

    search_fields = ('member__username', 'book__title')
    ordering = ('-reserved_at',)
