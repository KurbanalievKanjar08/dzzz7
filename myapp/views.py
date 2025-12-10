from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import Comment
from .serializers import CommentSerializer
from .pagination import CommentPagination # 3-этаптан импорттоо

# Swagger үчүн кошумча импорт
from drf_yasg.utils import swagger_auto_schema

# /comments/ эндпоинти үчүн: GET (тизме), POST (түзүү)
@swagger_auto_schema(
    method='get',
    operation_summary="Бардык комментарийлерди тизмелөө (пагинация менен)",
)
@swagger_auto_schema(
    method='post',
    operation_summary="Жаңы комментарий түзүү",
    request_body=CommentSerializer,
)
@api_view(['GET', 'POST'])
def comment_list_create(request):
    if request.method == 'GET':
        # Тизме жана пагинация
        comments = Comment.objects.all()
        paginator = CommentPagination()
        page = paginator.paginate_queryset(comments, request)
        if page is not None:
            serializer = CommentSerializer(page, many=True)
            return paginator.get_paginated_response(serializer.data)

        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        # Жаңы комментарий түзүү
        serializer = CommentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# /comments/<id>/ эндпоинти үчүн: GET (бир), PUT (жаңыртуу), DELETE (өчүрүү)
@swagger_auto_schema(
    method='get',
    operation_summary="ID боюнча бир комментарийди алуу",
)
@swagger_auto_schema(
    method='put',
    operation_summary="Комментарийди толугу менен жаңыртуу",
    request_body=CommentSerializer,
)
@swagger_auto_schema(
    method='delete',
    operation_summary="Комментарийди өчүрүү",
)
@api_view(['GET', 'PUT', 'DELETE'])
def comment_detail_update_delete(request, pk):
    comment = get_object_or_404(Comment, pk=pk)

    if request.method == 'GET':
        serializer = CommentSerializer(comment)
        return Response(serializer.data)

    elif request.method == 'PUT':
        # Эскертүү: partial=False, толук жаңыртуу талап кылынат
        serializer = CommentSerializer(comment, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        comment.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)