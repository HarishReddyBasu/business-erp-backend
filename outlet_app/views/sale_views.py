from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from outlet_app.models import Sale
from outlet_app.serializers.sale_serializers import SaleSerializer

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def sale_list(request):
    """
    List all sales.
    """
    sales = Sale.objects.select_related(
        "outlet", "customer", "created_by"
    ).order_by("-created_at")

    serializer = SaleSerializer(sales, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def sale_detail(request, sale_uuid):
    """
    Retrieve a single sale by UUID.
    """
    sale = get_object_or_404(Sale, uuid_code=sale_uuid)
    serializer = SaleSerializer(sale)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def sale_create(request):
    """
    Create a new sale.
    """
    serializer = SaleSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    sale = serializer.save(
        created_by=request.user.employee
    )

    return Response(
        SaleSerializer(sale).data,
        status=status.HTTP_201_CREATED
    )
