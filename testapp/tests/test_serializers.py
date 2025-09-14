from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        
    def test_serializer_valid_data(self):
        data = {'num1': 10.0, 'num2': 5.0, 'operation': 'add'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_serializer_invalid_data_division_by_zero(self):
        data = {'num1': 10.0, 'num2': 0.0, 'operation': 'divide'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0], 'Division by zero is not allowed.')

    def test_serializer_read_only_fields(self):
        data = {'num1': 10.0, 'num2': 5.0, 'operation': 'add', 'result': 20.0, 'timestamp': '2024-01-01T00:00:00Z'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())  # The presence of read_only_fields shouldn't invalidate other fields
        validated_data = serializer.validated_data
        self.assertNotIn('result', validated_data)
        self.assertNotIn('timestamp', validated_data)