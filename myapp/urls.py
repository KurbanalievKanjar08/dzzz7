from django.urls import path
from . import views

urlpatterns = [
    # /comments/
    path('comments/', views.comment_list_create, name='comment-list-create'),

    # /comments/<id>/
    path('comments/<int:pk>/', views.comment_detail_update_delete, name='comment-detail-update-delete'),
]