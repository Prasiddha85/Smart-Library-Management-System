from django.shortcuts import render, get_object_or_404
from apps.purchases.models import Purchase
from apps.books.models import Book
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView
from django.views.decorators.csrf import ensure_csrf_cookie

@ensure_csrf_cookie
def purchase_page(request):
    book_id = request.GET.get("book_id")

    book = get_object_or_404(Book, id=book_id)

    return render(request, "purchases/purchases.html", {
        "book": book,
    })


def purchases_list(request):
    data = Purchase.objects.all().order_by("-created_at")

    context = {
        "purchases": data,
        "total_purchases": data.count(),
        "completed_count": data.filter(status="Completed").count(),
        "pending_count": data.filter(status="Pending").count(),
        "cancelled_count": data.filter(status="Cancelled").count(),
    }

    return render(request,"purchases/purchases_list.html",context)



class MyPurchasesView(LoginRequiredMixin, ListView):
    model = Purchase
    template_name = "purchases/my_purchases.html"
    context_object_name = "purchases"
    login_url = "/smart-library/accounts/login/"

    def get_queryset(self):
        return Purchase.objects.filter(user=self.request.user).select_related("book").order_by("-created_at")