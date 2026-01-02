from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from django.shortcuts import get_object_or_404

from purchase_app.models import GRN
from purchase_app.serializers.grn_serializers import GRNSerializer
from inventory_app.services.stock_movement_service import create_grn_stock_movements


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def grn_list(request):
    if request.method == "GET":
        grns = GRN.objects.all()
        serializer = GRNSerializer(grns, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "POST":
        serializer = GRNSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(
                created_by=request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET", "PUT", "DELETE"])
@permission_classes([IsAuthenticated])
def grn_detail(request, uuid_code):
    try:
        grn = GRN.objects.get(uuid_code=uuid_code)
    except GRN.DoesNotExist:
        return Response(
            {"message": "GRN not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == "GET":
        serializer = GRNSerializer(grn)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "PUT":
        serializer = GRNSerializer(
            grn,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            serializer.save(updated_by=request.user.employee)
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        grn.is_active = False
        grn.updated_by = request.user.employee
        grn.save(update_fields=["is_active", "updated_by"])
        return Response(
            {"message": "GRN deactivated successfully"},
            status=status.HTTP_200_OK
        )

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def grn_post(request, grn_uuid):
    """
    Post a GRN and update stock.
    """
    grn = get_object_or_404(GRN, uuid_code=grn_uuid)

    if grn.status != "DRAFT":
        return Response(
            {"message": "GRN already posted"},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Mark GRN as posted
    grn.status = "POSTED"
    grn.updated_by = request.user.employee
    grn.save(update_fields=["status", "updated_by"])

    # Stock IN happens here
    create_grn_stock_movements(grn)

    return Response(
        {"message": "GRN posted and stock updated"},
        status=status.HTTP_200_OK
    )
