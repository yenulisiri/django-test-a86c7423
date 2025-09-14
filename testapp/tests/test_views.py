from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)
        self.calculation_url = reverse('calculator')  # Use the name from urls.py

    def test_addition_positive_floats(self):
        """TC001: Successfully add two positive floating-point numbers"""
        data = {'num1': 2.5, 'num2': 3.5, 'operation': 'add'}
        response = self.client.post(self.calculation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('result', response.data)
        self.assertEqual(response.data['result'], 6.0)

    def test_addition_positive_negative_floats(self):
        """TC002: Successfully add a positive and a negative floating-point number"""
        data = {'num1': 5.0, 'num2': -2.0, 'operation': 'add'}
        response = self.client.post(self.calculation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('result', response.data)
        self.assertEqual(response.data['result'], 3.0)

    def test_addition_non_numeric_input(self):
        """TC003: Reject addition with non-numeric input"""
        data = {'num1': 'abc', 'num2': 2.0, 'operation': 'add'}
        response = self.client.post(self.calculation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)  # Changed from 'error' as it uses serializer errors

    def test_addition_missing_input(self):
        """TC004: Reject addition with missing input parameter"""
        data = {'num1': 3.0, 'operation': 'add'}
        response = self.client.post(self.calculation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)  # Changed from 'error' as it uses serializer errors

    def test_subtraction_positive_floats(self):
        """SUB_001: Subtract Two Positive Floats"""
        data = {'num1': 10.5, 'num2': 5.25, 'operation': 'subtract'}
        response = self.client.post(self.calculation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('result', response.data)
        self.assertEqual(response.data['result'], 5.25)

    def test_subtraction_negative_from_positive(self):
        """SUB_002: Subtract Negative Float from Positive Float"""
        data = {'num1': 10.0, 'num2': -5.0, 'operation': 'subtract'}
        response = self.client.post(self.calculation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('result', response.data)
        self.assertEqual(response.data['result'], 15.0)

    def test_subtraction_non_numeric_input(self):
         """SUB_003: Reject Non-Numeric Input"""
         data = {'num1': 'abc', 'num2': 5.0, 'operation': 'subtract'}
         response = self.client.post(self.calculation_url, data, format='json')
         self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
         self.assertIn('num1', response.data)

    def test_subtraction_missing_input(self):
        """SUB_004: Reject Missing Input"""
        data = {'num1': 10.0, 'operation': 'subtract'}
        response = self.client.post(self.calculation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

    def test_multiplication_positive_floats(self):
        """TC001: Multiply two positive floats"""
        data = {'num1': 2.5, 'num2': 4.0, 'operation': 'multiply'}
        response = self.client.post(self.calculation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('result', response.data)
        self.assertEqual(response.data['result'], 10.0)

    def test_multiplication_positive_and_negative(self):
        """TC002: Multiply a positive and a negative float"""
        data = {'num1': 2.5, 'num2': -4.0, 'operation': 'multiply'}
        response = self.client.post(self.calculation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('result', response.data)
        self.assertEqual(response.data['result'], -10.0)

    def test_multiplication_non_numeric_input(self):
        """TC003: Reject multiplication with a non-numeric input"""
        data = {'num1': 'abc', 'num2': 4.0, 'operation': 'multiply'}
        response = self.client.post(self.calculation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_multiplication_missing_input(self):
        """TC004: Reject multiplication with missing input parameter"""
        data = {'num1': 2.0, 'operation': 'multiply'}
        response = self.client.post(self.calculation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

    def test_division_positive_floats(self):
        """TC001: Divide two positive floats"""
        data = {'num1': 10.0, 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(self.calculation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('result', response.data)
        self.assertEqual(response.data['result'], 5.0)

    def test_division_negative_by_positive(self):
        """TC002: Divide a negative float by a positive float"""
        data = {'num1': -10.0, 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(self.calculation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('result', response.data)
        self.assertEqual(response.data['result'], -5.0)

    def test_division_by_zero(self):
        """TC003: Divide by zero"""
        data = {'num1': 10.0, 'num2': 0.0, 'operation': 'divide'}
        response = self.client.post(self.calculation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(response.data['error'], 'Division by zero')

    def test_division_non_numeric_input(self):
        """TC004: Invalid input: non-numeric input"""
        data = {'num1': 'abc', 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(self.calculation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_retrieve_all_calculations(self):
        Calculation.objects.create(num1=10.0, num2=5.0, operation='add', result=15.0)
        Calculation.objects.create(num1=20.0, num2=10.0, operation='subtract', result=10.0)

        response = self.client.get(self.calculation_url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_retrieve_single_calculation(self):
        calculation = Calculation.objects.create(num1=10.0, num2=5.0, operation='add', result=15.0)
        url = self.calculation_url + '?id=' + str(calculation.id)
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 15.0)

    def test_retrieve_nonexistent_calculation(self):
         url = self.calculation_url + '?id=999'
         response = self.client.get(url, format='json')
         self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
         self.assertIn('error', response.data)

    def test_delete_all_calculations(self):
         Calculation.objects.create(num1=10.0, num2=5.0, operation='add', result=15.0)
         Calculation.objects.create(num1=20.0, num2=10.0, operation='subtract', result=10.0)

         response = self.client.delete(self.calculation_url, format='json')
         self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
         self.assertEqual(Calculation.objects.count(), 0)