from django.shortcuts import render
from receipts.models import ExpenseCategory, Account, Receipt
from django.contrib.auth.decorators import login_required
# Create your views here.

@login_required
def Show_Receipts (request):
    receipts_list = Receipt.objects.filter(purchaser=request.user)
    context = {
        "receipts_list": receipts_list
    }
    return render (request, "receipts/list.html", context)
