from django.urls import path
from . import views

urlpatterns =[
    path("",views.payment_list),
    path("<int:id>/",views.get_payment_by_id),
    path("create_payment/",views.create_payment),
    path("update_payment/<int:id>/",views.update_payment),
    path("delete_payment/<int:id>/",views.delete_payment)
]