from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculatorAPIView(APIView):
    """
    API endpoint for performing calculations.
    """

    def post(self, request):
        """
        Performs the calculation based on the provided data.
        """
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            num1 = serializer.validated_data['num1']
            num2 = serializer.validated_data['num2']
            operation = serializer.validated_data['operation']

            try:
                if operation == 'add':
                    result = num1 + num2
                elif operation == 'subtract':
                    result = num1 - num2
                elif operation == 'multiply':
                    result = num1 * num2
                elif operation == 'divide':
                    if num2 == 0:
                        return Response({"error": "Division by zero"}, status=status.HTTP_400_BAD_REQUEST)
                    result = num1 / num2
                else:
                    return Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)

                serializer.save(result=result)
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        """
        Returns all calculations or a single calculation by id.
        """
        calculation_id = request.query_params.get('id')
        if calculation_id:
            try:
                calculation = Calculation.objects.get(pk=calculation_id)
                serializer = CalculationSerializer(calculation)
                return Response(serializer.data)
            except Calculation.DoesNotExist:
                return Response({"error": "Calculation not found"}, status=status.HTTP_404_NOT_FOUND)
        else:
            calculations = Calculation.objects.all()
            serializer = CalculationSerializer(calculations, many=True)
            return Response(serializer.data)

    def delete(self, request):
        """
        Deletes all calculations
        """
        Calculation.objects.all().delete()
        return Response(status=status.HTTP_204_NO_CONTENT)