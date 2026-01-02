from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from purchase_app.models import GRNItem
from purchase_app.serializers.grn_item_serializers import GRNItemSerializer

@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def grn_item_list(request):
    if request.method == "GET":
        items = GRNItem.objects.all()
        serializer = GRNItemSerializer(items, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "POST":
        serializer = GRNItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(
                created_by=request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET", "PUT", "DELETE"])
@permission_classes([IsAuthenticated])
def grn_item_detail(request, uuid_code):
    try:
        grn_item = GRNItem.objects.get(uuid_code=uuid_code)
    except GRNItem.DoesNotExist:
        return Response(
            {"message": "GRN item not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == "GET":
        serializer = GRNItemSerializer(grn_item)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "PUT":
        serializer = GRNItemSerializer(
            grn_item,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            serializer.save(updated_by=request.user.employee)
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        grn_item.is_active = False
        grn_item.updated_by = request.user.employee
        grn_item.save(update_fields=["is_active", "updated_by"])
        return Response(
            {"message": "GRN item deactivated successfully"},
            status=status.HTTP_200_OK
        )