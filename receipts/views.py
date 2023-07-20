from django.shortcuts import render, redirect
from receipts.models import ExpenseCategory, Account, Receipt
from django.contrib.auth.decorators import login_required
from receipts.forms import CreateReceipt
# Create your views here.

@login_required
def Show_Receipts (request):
    receipts_list = Receipt.objects.filter(purchaser=request.user)
    context = {
        "receipts_list": receipts_list
    }
    return render (request, "receipts/list.html", context)

@login_required
def create_receipt(request):
    if request.method == "POST":
        form = CreateReceipt(request.POST)
        if form.is_valid():
            receipt = form.save(False)
            receipt.purchaser = request.user
            receipt.save()
            return redirect ("home")
    else:
        form = CreateReceipt
    context = {
        "form": form
    }
    return render(request, "receipts/create.html", context)
