from django.urls import path
from . import views


urlpatterns = [
    path("", views.deal_list, name="deal_list"),
    path("create/", views.create_deal, name="deal_create"),
    path("<int:deal_id>/update/", views.update_deal, name="deal_update"),
    path("<int:deal_id>/stage/", views.update_deal_stage, name="deal_stage_update")
]
