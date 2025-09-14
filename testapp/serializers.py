from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = '__all__'
        read_only_fields = ('result', 'timestamp')

    def validate(self, data):
        """
        Check that num2 is not zero when operation is division.
        """
        if data['operation'] == 'divide' and data['num2'] == 0:
            raise serializers.ValidationError("Division by zero is not allowed.")
        return data