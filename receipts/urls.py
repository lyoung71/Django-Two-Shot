from django.urls import path
from receipts.views import Show_Receipts, create_receipt

urlpatterns = [
    path("", Show_Receipts, name ="home"),
    path("create/", create_receipt, name = "create_receipt")
]
