from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from purchase_app.models import PaymentRecord
from purchase_app.serializers.payment_record_serializers import PaymentRecordSerializer

@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def payment_record_list(request):
    if request.method == "GET":
        payments = PaymentRecord.objects.all()
        serializer = PaymentRecordSerializer(payments, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "POST":
        serializer = PaymentRecordSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(
                created_by=request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET", "PUT", "DELETE"])
@permission_classes([IsAuthenticated])
def payment_record_detail(request, uuid_code):
    try:
        payment = PaymentRecord.objects.get(uuid_code=uuid_code)
    except PaymentRecord.DoesNotExist:
        return Response(
            {"message": "Payment record not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == "GET":
        serializer = PaymentRecordSerializer(payment)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "PUT":
        serializer = PaymentRecordSerializer(
            payment,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            serializer.save(updated_by=request.user.employee)
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        payment.is_active = False
        payment.updated_by = request.user.employee
        payment.save(update_fields=["is_active", "updated_by"])
        return Response(
            {"message": "Payment record deactivated successfully"},
            status=status.HTTP_200_OK
        )
