from django.contrib import admin
from apps.circulation.models import Circulation


@admin.register(Circulation)
class CirculationAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'member',
        'book',
        'issued_by',
        'issued_at',
        'due_date',
        'status',
        'returned_at',
    )

    list_filter = ('status', 'issued_at', 'due_date')
    search_fields = ('member__username', 'book__title')
