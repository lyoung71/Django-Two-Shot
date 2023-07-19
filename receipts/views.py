from django.shortcuts import render
from receipts.models import ExpenseCategory, Account, Receipt
# Create your views here.

def Show_Receipts (request):
    receipts_list = Receipt.objects.all()
    context = {
        "receipts_list": receipts_list
    }
    return render (request, "receipts/list.html", context )
