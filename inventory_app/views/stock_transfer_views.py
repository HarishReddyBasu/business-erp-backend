from datetime import timezone
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from inventory_app.models import StockTransfer, StockTransferRequest,StockMovement
from inventory_app.serializers.stock_transfer_serializers import StockTransferSerializer
from inventory_app.services.stock_movement_service import apply_stock_movement_to_stock


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def stock_transfer_create(request, request_uuid):
    """
    Dispatch stock based on an approved transfer request
    """
    transfer_request = get_object_or_404(
        StockTransferRequest,
        uuid_code=request_uuid,
        status="APPROVED"
    )

    serializer = StockTransferSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    employee = request.user.employee

    transfer = serializer.save(
        transfer_request=transfer_request,
        executed_by=employee
    )

    movement_out=StockMovement.objects.create(
        product=transfer_request.product,
        warehouse=transfer.source_warehouse,
        outlet=transfer.source_outlet,
        movement_type="TRANSFER_OUT",
        quantity=-transfer_request.total_quantity,
        reference_model="StockTransfer",
        reference_id=transfer.uuid_code,
        remarks=transfer.remarks,
        created_by=employee
    )
    apply_stock_movement_to_stock(movement_out)

    return Response(
        StockTransferSerializer(transfer).data,
        status=status.HTTP_201_CREATED
    )

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def stock_transfer_receive(request, transfer_uuid):
    """
    Confirm receipt of stock transfer
    """
    transfer = get_object_or_404(
        StockTransfer,
        uuid_code=transfer_uuid,
        status="IN_PROGRESS"
    )

    employee = request.user.employee

    transfer.received_by = employee
    transfer.received_at = timezone.now()
    transfer.status = "COMPLETED"
    transfer.updated_by = employee

    transfer.save(
        update_fields=[
            "received_by",
            "received_at",
            "status",
            "updated_by",
            "updated_at",
        ]
    )

    movement_in=StockMovement.objects.create(
        product=transfer.transfer_request.product,
        warehouse=transfer.destination_warehouse,
        outlet=transfer.destination_outlet,
        movement_type="TRANSFER_IN",
        quantity=transfer.transfer_request.total_quantity,
        reference_model="StockTransfer",
        reference_id=transfer.uuid_code,
        remarks=transfer.remarks,
        created_by=employee
    )
    apply_stock_movement_to_stock(movement_in)

    serializer = StockTransferSerializer(transfer)
    return Response(
        {"message": "Stock transfer completed successfully"},
        serializer.data, status=status.HTTP_200_OK)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def stock_transfer_list(request):
    """
    List all stock transfers
    """
    transfers = StockTransfer.objects.all().order_by("-created_at")
    serializer = StockTransferSerializer(transfers, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def stock_transfer_detail(request, transfer_uuid):
    """
    Get a specific stock transfer
    """
    transfer = get_object_or_404(
        StockTransfer,
        uuid_code=transfer_uuid
    )
    serializer = StockTransferSerializer(transfer)
    return Response(serializer.data, status=status.HTTP_200_OK)
