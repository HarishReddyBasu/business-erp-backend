from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from outlet_app.models import OutletOrderRequest, OutletOrderRequestItem
from outlet_app.serializers.outlet_order_request_item_serializers import OutletOrderRequestItemSerializer

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def outlet_order_request_item_list(request, request_uuid):
    """
    List all items for a specific outlet order request.
    """
    order_request = get_object_or_404(
        OutletOrderRequest,
        uuid_code=request_uuid
    )

    items = OutletOrderRequestItem.objects.filter(
        order_request=order_request
    ).select_related("product")

    serializer = OutletOrderRequestItemSerializer(items, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def outlet_order_request_item_detail(request, item_uuid):
    """
    Retrieve a specific outlet order request item.
    """
    item = get_object_or_404(
        OutletOrderRequestItem,
        uuid_code=item_uuid
    )

    serializer = OutletOrderRequestItemSerializer(item)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def outlet_order_request_item_create(request):
    """
    Add a product to an outlet order request.
    """
    serializer = OutletOrderRequestItemSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    item = serializer.save(
        created_by=request.user.employee
    )

    return Response(
        OutletOrderRequestItemSerializer(item).data,
        status=status.HTTP_201_CREATED
    )
