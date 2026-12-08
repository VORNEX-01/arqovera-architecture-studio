from rest_framework.test import APITestCase
from rest_framework import status
from .models import Product, Inquiry

class StudioApiTests(APITestCase):
    def setUp(self):
        Product.objects.create(name='Eames Lounge Chair',brand='Vitra',category='Seating',designer='Charles Eames',year='1956',price='8759.00',currency='EUR',image='https://images.unsplash.com/example.jpg',description='A classic lounge chair.')
    def test_health(self):
        response=self.client.get('/api/health/')
        self.assertEqual(response.status_code,status.HTTP_200_OK)
        self.assertEqual(response.data['status'],'online')
    def test_catalogue_search(self):
        response=self.client.get('/api/products/?search=Vitra')
        self.assertEqual(response.status_code,status.HTTP_200_OK)
        self.assertEqual(len(response.data),1)
        self.assertEqual(response.data[0]['name'],'Eames Lounge Chair')
    def test_enquiry_submission(self):
        response=self.client.post('/api/inquiries/',{'name':'Alex Morgan','email':'alex@example.com','project_type':'Architecture','budget':'€150k–€500k','message':'A new residential project.'},format='json')
        self.assertEqual(response.status_code,status.HTTP_201_CREATED)
        self.assertEqual(Inquiry.objects.count(),1)
