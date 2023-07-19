from django.urls import path
from receipts.views import Show_Receipts

urlpatterns = [
    path("", Show_Receipts, name ="home"),
]
