from django.test import TestCase
from restaurant.models import Menu, Booking
from datetime import datetime


class MenuModelTest(TestCase):
    def setUp(self):
        self.item = Menu.objects.create(
            title='Bruschetta',
            price=6.99,
            inventory=20
        )

    def test_menu_item_creation(self):
        self.assertEqual(self.item.title, 'Bruschetta')
        self.assertEqual(float(self.item.price), 6.99)
        self.assertEqual(self.item.inventory, 20)

    def test_menu_str(self):
        self.assertEqual(str(self.item), 'Bruschetta : 6.99')

    def test_menu_item_update(self):
        self.item.price = 8.99
        self.item.save()
        updated = Menu.objects.get(pk=self.item.pk)
        self.assertEqual(float(updated.price), 8.99)

    def test_menu_item_delete(self):
        item_id = self.item.pk
        self.item.delete()
        self.assertFalse(Menu.objects.filter(pk=item_id).exists())


class BookingModelTest(TestCase):
    def setUp(self):
        self.booking = Booking.objects.create(
            name='John Doe',
            no_of_guests=4,
            booking_date='2024-12-15T18:00:00Z'
        )

    def test_booking_creation(self):
        self.assertEqual(self.booking.name, 'John Doe')
        self.assertEqual(self.booking.no_of_guests, 4)

    def test_booking_str(self):
        self.assertIn('John Doe', str(self.booking))
