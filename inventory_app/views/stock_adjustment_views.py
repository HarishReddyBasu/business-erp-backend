from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from django.shortcuts import get_object_or_404

from inventory_app.models import StockAdjustment,StockMovement
from inventory_app.serializers.stock_adjustment_serializers import StockAdjustmentSerializer

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def     stock_adjustment_create(request):
    """
    Create stock adjustment and corresponding stock movement.
    """
    serializer = StockAdjustmentSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # 1️⃣ Create StockAdjustment
    adjustment = serializer.save(
        adjusted_by=request.user.employee
    )

    # 2️⃣ Determine movement type
    movement_type = (
        "ADJUSTMENT_IN"
        if adjustment.quantity > 0
        else "ADJUSTMENT_OUT"
    )

    # 3️⃣ Create StockMovement (ledger entry)
    StockMovement.objects.create(
        product=adjustment.product,
        warehouse=adjustment.warehouse,
        outlet=adjustment.outlet,
        movement_type=movement_type,
        quantity=adjustment.quantity,
        reference_model="StockAdjustment",
        reference_id=adjustment.uuid_code,
        remarks=adjustment.remarks,
        created_by=request.user.employee
    )

    return Response(
        StockAdjustmentSerializer(adjustment).data,
        status=status.HTTP_201_CREATED
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def stock_adjustment_list(request):
    """
    List all stock adjustments.
    """
    adjustments = StockAdjustment.objects.all().order_by("-created_at")
    serializer = StockAdjustmentSerializer(adjustments, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def stock_adjustment_detail(request, adjustment_uuid):
    """
    Retrieve a single stock adjustment.
    """
    adjustment = get_object_or_404(
        StockAdjustment,
        uuid_code=adjustment_uuid
    )
    serializer = StockAdjustmentSerializer(adjustment)
    return Response(serializer.data, status=status.HTTP_200_OK)
