from django.shortcuts import render, redirect, get_object_or_404
from .forms import CustomerForm
from customers.models import Customer
from django.contrib import messages
from django.db.models import ProtectedError
# Create your views here.

def create_customer(request):
    
    if request.method == "POST":
        form = CustomerForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("customer_create")
    else:
        form = CustomerForm()
    return render(request, "customers/create.html", {"form": form})


def customer_list(request):
    customers = Customer.objects.all()
    return render(request, "customers/list.html", {"customers": customers})


def update_customer(request, customer_id):
    customer = get_object_or_404(Customer, pk=customer_id)
    if request.method == "POST":
        form = CustomerForm(request.POST, instance=customer)

        if form.is_valid():
            form.save()
            return redirect("customer_list")
    else:
        form = CustomerForm(instance=customer)

    return render(request, "customers/update.html", {"form": form}) 
        

def delete_customer(request, customer_id):
    customer = get_object_or_404(Customer, pk=customer_id)

    if request.method == "POST":
        try:
            customer.delete()
        except ProtectedError:
            messages.error(request, "Невозможно удалить клиента: у него есть связанные сделки.")

        return redirect("customer_list")

    return render(request, "customers/delete.html", {"customer": customer})