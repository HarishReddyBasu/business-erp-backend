from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from outlet_app.models import OutletOrderRequest
from outlet_app.serializers.outlet_order_request_serializers import OutletOrderRequestSerializer

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def outlet_order_request_list(request):
    """
    List all outlet order requests.
    """
    requests = OutletOrderRequest.objects.select_related(
        "outlet", "created_by"
    ).order_by("-created_at")

    serializer = OutletOrderRequestSerializer(requests, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def outlet_order_request_detail(request, request_uuid):
    """
    Retrieve a specific outlet order request.
    """
    order_request = get_object_or_404(
        OutletOrderRequest,
        uuid_code=request_uuid
    )

    serializer = OutletOrderRequestSerializer(order_request)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def outlet_order_request_create(request):
    """
    Create a new outlet order request.
    """
    serializer = OutletOrderRequestSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    order_request = serializer.save(
        created_by=request.user.employee
    )

    return Response(
        OutletOrderRequestSerializer(order_request).data,
        status=status.HTTP_201_CREATED
    )
