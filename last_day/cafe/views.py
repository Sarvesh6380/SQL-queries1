from datetime import datetime, time, timedelta
from decimal import Decimal

from django.contrib import messages
from django.db import transaction
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone

from .forms import ExpenseForm, MenuItemForm, ReservationForm
from .models import Expense, MenuItem, Order, OrderItem, Reservation


def dashboard(request):
    today = timezone.localdate()
    today_start = timezone.make_aware(datetime.combine(today, time.min))
    tomorrow_start = today_start + timedelta(days=1)
    today_orders = Order.objects.filter(
        payment_status=Order.PaymentStatus.PAID,
        created_at__gte=today_start,
        created_at__lt=tomorrow_start,
    ).prefetch_related("items")
    revenue = sum((order.total for order in today_orders), Decimal("0.00"))
    return render(request, "dashboard.html", {
        "menu_count": MenuItem.objects.filter(is_available=True).count(),
        "upcoming_reservations": Reservation.objects.filter(
            reserved_for__gte=timezone.now(),
            status__in=[Reservation.Status.PENDING, Reservation.Status.CONFIRMED],
        ).count(),
        "today_revenue": revenue,
        "recent_orders": Order.objects.prefetch_related("items")[:5],
        "today": today,
    })


def menu_list(request):
    selected_food_type = request.GET.get("food_type", "")
    valid_food_types = dict(MenuItem.FoodType.choices)
    if selected_food_type not in valid_food_types:
        selected_food_type = ""
    menu_items = MenuItem.objects.all()
    if selected_food_type:
        menu_items = menu_items.filter(food_type=selected_food_type)
    return render(request, "menu_list.html", {
        "menu_items": menu_items,
        "food_types": MenuItem.FoodType.choices,
        "selected_food_type": selected_food_type,
    })


def menu_create(request):
    initial = {}
    food_type = request.GET.get("food_type")
    if food_type in dict(MenuItem.FoodType.choices):
        initial["food_type"] = food_type
    form = MenuItemForm(request.POST or None, initial=initial)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Menu item saved.")
        return redirect(f"{reverse('menu_list')}?food_type={form.instance.food_type}")
    return render(request, "form.html", {"form": form, "action": "Add menu item", "cancel_url": "menu_list"})


def menu_update(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    form = MenuItemForm(request.POST or None, instance=item)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Menu item saved.")
        return redirect(f"{reverse('menu_list')}?food_type={form.instance.food_type}")
    return render(request, "form.html", {"form": form, "action": "Edit menu item", "cancel_url": "menu_list"})


def menu_delete(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    if request.method == "POST":
        item.delete()
        messages.success(request, "Menu item deleted.")
        return redirect("menu_list")
    return render(request, "confirm_delete.html", {"object": item, "cancel_url": "menu_list"})


def reservation_list(request):
    return render(request, "reservation_list.html", {"reservations": Reservation.objects.all()})


def reservation_create(request):
    form = ReservationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Reservation saved.")
        return redirect("reservation_list")
    return render(request, "form.html", {"form": form, "action": "New reservation", "cancel_url": "reservation_list"})


def reservation_update(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    form = ReservationForm(request.POST or None, instance=reservation)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Reservation saved.")
        return redirect("reservation_list")
    return render(request, "form.html", {"form": form, "action": "Edit reservation", "cancel_url": "reservation_list"})


def reservation_delete(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    if request.method == "POST":
        reservation.delete()
        messages.success(request, "Reservation deleted.")
        return redirect("reservation_list")
    return render(request, "confirm_delete.html", {"object": reservation, "cancel_url": "reservation_list"})


def expense_list(request):
    expenses = Expense.objects.all()
    total = expenses.aggregate(total=Sum("amount"))["total"] or Decimal("0.00")
    return render(request, "expense_list.html", {"expenses": expenses, "total": total})


def expense_create(request):
    form = ExpenseForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Expense recorded.")
        return redirect("expense_list")
    return render(request, "form.html", {"form": form, "action": "Record expense", "cancel_url": "expense_list"})


def expense_delete(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    if request.method == "POST":
        expense.delete()
        messages.success(request, "Expense deleted.")
        return redirect("expense_list")
    return render(request, "confirm_delete.html", {"object": expense, "cancel_url": "expense_list"})


def order_list(request):
    orders = Order.objects.prefetch_related("items")
    return render(request, "order_list.html", {"orders": orders})


@transaction.atomic
def order_create(request):
    available_items = MenuItem.objects.filter(is_available=True)
    if request.method == "POST":
        quantities = []
        try:
            for item in available_items:
                quantity = int(request.POST.get(f"quantity_{item.pk}", "0"))
                if quantity < 0 or quantity > 99:
                    raise ValueError
                if quantity:
                    quantities.append((item, quantity))
        except ValueError:
            messages.error(request, "Enter a quantity between 0 and 99 for each item.")
        else:
            if not quantities:
                messages.error(request, "Choose at least one menu item for the bill.")
            else:
                order = Order.objects.create(
                    customer_name=request.POST.get("customer_name", "").strip()[:120]
                )
                OrderItem.objects.bulk_create([
                    OrderItem(
                        order=order,
                        item_name=item.name,
                        unit_price=item.price,
                        quantity=quantity,
                    )
                    for item, quantity in quantities
                ])
                messages.success(request, f"Bill #{order.pk} created.")
                return redirect("order_detail", pk=order.pk)
    return render(request, "order_create.html", {"menu_items": available_items})


def order_detail(request, pk):
    order = get_object_or_404(Order.objects.prefetch_related("items"), pk=pk)
    if request.method == "POST" and request.POST.get("action") == "mark_paid":
        order.payment_status = Order.PaymentStatus.PAID
        order.save(update_fields=["payment_status"])
        messages.success(request, "Bill marked as paid.")
        return redirect("order_detail", pk=order.pk)
    return render(request, "order_detail.html", {"order": order})
