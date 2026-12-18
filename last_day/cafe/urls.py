from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("menu/", views.menu_list, name="menu_list"),
    path("menu/add/", views.menu_create, name="menu_create"),
    path("menu/<int:pk>/edit/", views.menu_update, name="menu_update"),
    path("menu/<int:pk>/delete/", views.menu_delete, name="menu_delete"),
    path("reservations/", views.reservation_list, name="reservation_list"),
    path("reservations/add/", views.reservation_create, name="reservation_create"),
    path("reservations/<int:pk>/edit/", views.reservation_update, name="reservation_update"),
    path("reservations/<int:pk>/delete/", views.reservation_delete, name="reservation_delete"),
    path("costs/", views.expense_list, name="expense_list"),
    path("costs/add/", views.expense_create, name="expense_create"),
    path("costs/<int:pk>/delete/", views.expense_delete, name="expense_delete"),
    path("bills/", views.order_list, name="order_list"),
    path("bills/new/", views.order_create, name="order_create"),
    path("bills/<int:pk>/", views.order_detail, name="order_detail"),
]
