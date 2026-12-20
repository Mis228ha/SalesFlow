from django.urls import path
from . import views

urlpatterns = [
    path("create/", views.create_customer, name="customer_create"),
    path("", views.customer_list, name="customer_list"),
    path("<int:customer_id>/update/", views.update_customer, name="customer_update"),
    path("<int:customer_id>/delete/", views.delete_customer, name="customer_delete")
]