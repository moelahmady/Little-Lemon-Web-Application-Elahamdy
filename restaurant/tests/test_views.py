from django.test import TestCase, Client
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from restaurant.models import Menu, Booking
from restaurant.serializers import MenuSerializer, BookingSerializer


class MenuViewTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)
        self.menu1 = Menu.objects.create(title='Bruschetta', price=6.99, inventory=20)
        self.menu2 = Menu.objects.create(title='Grilled Fish', price=15.99, inventory=10)
        self.menu3 = Menu.objects.create(title='Lemonade', price=3.99, inventory=50)

    def test_get_all_menu_items(self):
        response = self.client.get('/api/menu/')
        menus = Menu.objects.all()
        serializer = MenuSerializer(menus, many=True)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)

    def test_get_single_menu_item(self):
        response = self.client.get(f'/api/menu/{self.menu1.pk}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Bruschetta')

    def test_create_menu_item(self):
        data = {'title': 'Pasta', 'price': '12.99', 'inventory': 15}
        response = self.client.post('/api/menu/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Menu.objects.count(), 4)

    def test_update_menu_item(self):
        data = {'title': 'Bruschetta', 'price': '8.99', 'inventory': 20}
        response = self.client.put(f'/api/menu/{self.menu1.pk}/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.menu1.refresh_from_db()
        self.assertEqual(float(self.menu1.price), 8.99)

    def test_delete_menu_item(self):
        response = self.client.delete(f'/api/menu/{self.menu1.pk}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Menu.objects.count(), 2)

    def test_unauthenticated_access_denied(self):
        unauthenticated_client = APIClient()
        response = unauthenticated_client.get('/api/menu/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class BookingViewTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)
        self.booking = Booking.objects.create(
            name='John Doe',
            no_of_guests=4,
            booking_date='2024-12-15T18:00:00Z'
        )

    def test_get_all_bookings(self):
        response = self.client.get('/tables/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_booking(self):
        data = {
            'name': 'Jane Smith',
            'no_of_guests': 2,
            'booking_date': '2024-12-16T19:00:00Z'
        }
        response = self.client.post('/tables/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 2)

    def test_update_booking(self):
        data = {
            'name': 'John Doe',
            'no_of_guests': 6,
            'booking_date': '2024-12-15T18:00:00Z'
        }
        response = self.client.put(f'/tables/{self.booking.pk}/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.booking.refresh_from_db()
        self.assertEqual(self.booking.no_of_guests, 6)

    def test_delete_booking(self):
        response = self.client.delete(f'/tables/{self.booking.pk}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_unauthenticated_access_denied(self):
        unauthenticated_client = APIClient()
        response = unauthenticated_client.get('/tables/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class StaticPageTest(TestCase):
    def test_home_page(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_about_page(self):
        response = self.client.get('/about/')
        self.assertEqual(response.status_code, 200)
