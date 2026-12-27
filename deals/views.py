from django.shortcuts import render, redirect
from deals.models import Deal
from django.contrib import messages
from deals.forms import DealForm
from django.shortcuts import get_object_or_404


# Create your views here.


def deal_list(request):
    deals = Deal.objects.all()
    return render(request, "deals/list.html", {"deals": deals})


def create_deal(request):
    
    if request.method == "POST":
        form = DealForm(request.POST)
    
        if form.is_valid():
            form.save()
            messages.success(request, "Сделка успешно создана.")
            return redirect("deal_list")
    
    else:
        form = DealForm()
    return render(request, "deals/create.html", {"form": form})


def update_deal(request, deal_id):
    deal = get_object_or_404(Deal, pk=deal_id)
    if request.method == "POST":
        form = DealForm(request.POST, instance=deal)

        if form.is_valid():
            form.save()
            messages.success(request, "Сделка успешно обновлена.")
            return redirect("deal_list")
    else:
        form = DealForm(instance=deal)

    return render(request, "deals/update.html", {"form": form}) 