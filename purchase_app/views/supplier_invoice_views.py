from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from purchase_app.models import SupplierInvoice
from purchase_app.serializers.supplier_invoice_serializers import SupplierInvoiceSerializer

@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def supplier_invoice_list(request):
    if request.method == "GET":
        invoices = SupplierInvoice.objects.all()
        serializer = SupplierInvoiceSerializer(invoices, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "POST":
        serializer = SupplierInvoiceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(
                created_by=request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET", "PUT", "DELETE"])
@permission_classes([IsAuthenticated])
def supplier_invoice_detail(request, uuid_code):
    try:
        invoice = SupplierInvoice.objects.get(uuid_code=uuid_code)
    except SupplierInvoice.DoesNotExist:
        return Response(
            {"message": "Supplier invoice not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == "GET":
        serializer = SupplierInvoiceSerializer(invoice)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "PUT":
        serializer = SupplierInvoiceSerializer(
            invoice,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            serializer.save(updated_by=request.user.employee)
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        invoice.is_active = False
        invoice.updated_by = request.user.employee
        invoice.save(update_fields=["is_active", "updated_by"])
        return Response(
            {"message": "Supplier invoice deactivated successfully"},
            status=status.HTTP_200_OK
        )
