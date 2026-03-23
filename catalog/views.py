from django.shortcuts import render
from django.urls import reverse_lazy
from django.views import generic
from django import forms
from .models import Book
from django.contrib.auth.mixins import LoginRequiredMixin


def home(request):
    return render(request, "catalog/home.html")


class BookList(generic.ListView):
    model = Book
    template_name = "catalog/book_list.html"
    context_object_name = "books"

    def get_queryset(self):
        return Book.objects.all().order_by("-id")


class BookDetail(generic.DetailView):
    model = Book
    template_name = "catalog/book_detail.html"


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "author", "genre", "tags"]


class BookCreate(LoginRequiredMixin, generic.edit.CreateView):
    form_class = BookForm
    template_name = "catalog/book_form.html"
    success_url = reverse_lazy("book_list")


class BookUpdate(LoginRequiredMixin, generic.edit.UpdateView):
    model = Book
    form_class = BookForm
    template_name = "catalog/book_form.html"
    success_url = reverse_lazy("book_list")


class BookDelete(LoginRequiredMixin, generic.edit.DeleteView):
    model = Book
    template_name = "catalog/book_confirm_delete.html"
    success_url = reverse_lazy("book_list")