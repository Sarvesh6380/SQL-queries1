from datetime import timedelta
from decimal import Decimal

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Expense, MenuItem, Order, OrderItem, Reservation


class CafePageTests(TestCase):
    def setUp(self):
        self.coffee = MenuItem.objects.create(
            name="Filter coffee",
            category="Drinks",
            price=Decimal("120.50"),
        )
        self.cake = MenuItem.objects.create(
            name="Coffee cake",
            category="Desserts",
            price=Decimal("75.00"),
        )

    def test_pymysql_provides_django_mysql_driver_compatibility(self):
        import pymysql
        import MySQLdb

        from django.db.backends.mysql.base import Database

        self.assertIs(MySQLdb, pymysql)
        self.assertIs(Database, pymysql)

    def test_mysql_ssl_mode_is_translated_for_pymysql(self):
        from cafeproject.settings import database_config_from_url

        config = database_config_from_url(
            "mysql://user:pass@db.example:1234/cafe?ssl-mode=REQUIRED"
        )

        self.assertEqual(config["ENGINE"], "django.db.backends.mysql")
        self.assertEqual(config["OPTIONS"], {"ssl": {"check_hostname": False}})

    def test_dashboard_and_menu_render(self):
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Cafe Management")
        self.assertContains(response, "Cafe Dashboard")

        response = self.client.get(reverse("menu_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "₹120.50")

    def test_menu_filters_food_type_and_add_dish_keeps_selection(self):
        MenuItem.objects.create(
            name="Chicken sandwich",
            food_type=MenuItem.FoodType.NON_VEG,
            category="Snacks",
            price=Decimal("220.00"),
        )
        response = self.client.get(reverse("menu_list"), {"food_type": "veg"})
        self.assertContains(response, "Filter coffee")
        self.assertNotContains(response, "Chicken sandwich")

        response = self.client.get(reverse("menu_create"), {"food_type": "non_veg"})
        self.assertEqual(response.context["form"]["food_type"].value(), MenuItem.FoodType.NON_VEG)

        response = self.client.post(
            reverse("menu_create"),
            {
                "name": "Grilled chicken",
                "food_type": MenuItem.FoodType.NON_VEG,
                "category": "Main course",
                "description": "",
                "price": "350.00",
                "is_available": "on",
            },
        )
        self.assertRedirects(
            response,
            f"{reverse('menu_list')}?food_type=non_veg",
        )
        self.assertTrue(
            MenuItem.objects.filter(
                name="Grilled chicken",
                food_type=MenuItem.FoodType.NON_VEG,
            ).exists()
        )

    def test_management_pages_render(self):
        reservation = Reservation.objects.create(
            customer_name="Meera",
            phone="555-0100",
            party_size=2,
            table_number=3,
            reserved_for=timezone.now() + timedelta(days=2),
        )
        expense = Expense.objects.create(
            description="Coffee beans",
            category="Ingredients",
            amount=Decimal("850.00"),
        )
        order = Order.objects.create(customer_name="Asha")
        OrderItem.objects.create(
            order=order,
            item_name=self.coffee.name,
            unit_price=self.coffee.price,
            quantity=1,
        )
        pages = [
            "reservation_list",
            "reservation_create",
            "reservation_update",
            "reservation_delete",
            "expense_list",
            "expense_create",
            "expense_delete",
            "order_list",
            "order_create",
            "order_detail",
            "menu_create",
            "menu_update",
            "menu_delete",
        ]
        for page in pages:
            args = {
                "reservation_update": [reservation.pk],
                "reservation_delete": [reservation.pk],
                "expense_delete": [expense.pk],
                "order_detail": [order.pk],
                "menu_update": [self.coffee.pk],
                "menu_delete": [self.coffee.pk],
            }.get(page, [])
            with self.subTest(page=page):
                self.assertEqual(self.client.get(reverse(page, args=args)).status_code, 200)

    def test_order_creation_saves_price_snapshot_and_computes_total(self):
        response = self.client.post(
            reverse("order_create"),
            {
                "customer_name": "Asha",
                f"quantity_{self.coffee.pk}": "2",
                f"quantity_{self.cake.pk}": "1",
            },
        )
        order = Order.objects.get()
        self.assertRedirects(response, reverse("order_detail", args=[order.pk]))
        self.assertEqual(order.total, Decimal("316.00"))

        self.coffee.price = Decimal("150.00")
        self.coffee.save()
        self.assertEqual(order.items.get(item_name="Filter coffee").unit_price, Decimal("120.50"))
        self.assertEqual(order.total, Decimal("316.00"))

    def test_order_creation_requires_at_least_one_item(self):
        response = self.client.post(
            reverse("order_create"),
            {f"quantity_{self.coffee.pk}": "0", f"quantity_{self.cake.pk}": "0"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Order.objects.count(), 0)
        self.assertContains(response, "Choose at least one menu item")

    def test_bill_can_be_marked_paid(self):
        order = Order.objects.create()
        OrderItem.objects.create(
            order=order,
            item_name=self.coffee.name,
            unit_price=self.coffee.price,
            quantity=1,
        )
        response = self.client.post(
            reverse("order_detail", args=[order.pk]),
            {"action": "mark_paid"},
        )
        order.refresh_from_db()
        self.assertRedirects(response, reverse("order_detail", args=[order.pk]))
        self.assertEqual(order.payment_status, Order.PaymentStatus.PAID)

    def test_reservation_and_expense_can_be_created(self):
        reserved_for = timezone.localtime(timezone.now() + timedelta(days=2))
        response = self.client.post(
            reverse("reservation_create"),
            {
                "customer_name": "Meera",
                "phone": "555-0100",
                "party_size": "3",
                "table_number": "1",
                "reserved_for": reserved_for.strftime("%Y-%m-%dT%H:%M"),
                "status": Reservation.Status.CONFIRMED,
                "notes": "Window seat",
            },
        )
        self.assertRedirects(response, reverse("reservation_list"))
        self.assertEqual(Reservation.objects.get().party_size, 3)
        self.assertEqual(Reservation.objects.get().table_number, 1)

        response = self.client.post(
            reverse("reservation_create"),
            {
                "customer_name": "Ravi",
                "phone": "555-0101",
                "party_size": "2",
                "table_number": "1",
                "reserved_for": (reserved_for + timedelta(minutes=30)).strftime("%Y-%m-%dT%H:%M"),
                "status": Reservation.Status.CONFIRMED,
                "notes": "",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Reservation.objects.count(), 1)
        self.assertContains(response, "already reserved")

        response = self.client.post(
            reverse("expense_create"),
            {
                "description": "Coffee beans",
                "category": "Ingredients",
                "amount": "850.00",
                "spent_on": timezone.localdate().isoformat(),
            },
        )
        self.assertRedirects(response, reverse("expense_list"))
        self.assertEqual(Expense.objects.get().amount, Decimal("850.00"))

    def test_api_rejects_an_overlapping_table_reservation(self):
        reserved_for = timezone.now() + timedelta(days=2)
        Reservation.objects.create(
            customer_name="Meera",
            phone="555-0100",
            party_size=3,
            table_number=2,
            reserved_for=reserved_for,
            status=Reservation.Status.CONFIRMED,
        )
        response = self.client.post(
            reverse("reservation-list"),
            {
                "customer_name": "Ravi",
                "phone": "555-0101",
                "party_size": 2,
                "table_number": 2,
                "reserved_for": (reserved_for + timedelta(minutes=30)).isoformat(),
                "status": Reservation.Status.CONFIRMED,
                "notes": "",
            },
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(Reservation.objects.count(), 1)
