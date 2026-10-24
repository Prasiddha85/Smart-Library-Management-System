
from django.contrib.auth.models import User
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, TemplateView, DeleteView
from apps.accounts.mixins import LibrarianRequiredMixin
from apps.accounts.models import UserProfile, Role
from apps.accounts.forms import MemberForm, MemberUpdateForm


class MemberListView(LibrarianRequiredMixin, ListView):
    model = User
    template_name = 'accounts/member_list.html'
    context_object_name = 'members'


class MemberCreateView(LibrarianRequiredMixin, CreateView):
    model = User
    form_class = MemberForm
    template_name = 'accounts/create.html'
    success_url = reverse_lazy('member-list')

    def form_valid(self, form):
        user = form.save(commit=False)
        user.set_password(form.cleaned_data['password'])
        user.save()

        UserProfile.objects.create(
            user=user,
            role=Role.MEMBER
        )
        return super().form_valid(form)


class MemberUpdateView(LibrarianRequiredMixin, UpdateView):
    model = User
    form_class = MemberUpdateForm
    template_name = 'accounts/update.html'
    success_url = reverse_lazy('member-list')


class MemberDeleteView(LibrarianRequiredMixin, DeleteView):
    model = User
    template_name = 'accounts/delete.html'
    success_url = reverse_lazy('member-list')


class MembershipPlansView(TemplateView):
    template_name = 'accounts/membership_plan.html'