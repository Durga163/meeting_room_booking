from django.urls import path
from . import views

urlpatterns = [
    path('meeting-rooms/<int:room_id>/book/', views.book_room),
    path('meeting-rooms/available/', views.available_rooms),
]
