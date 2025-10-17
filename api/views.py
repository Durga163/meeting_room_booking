from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import MeetingRoom, BookingHistory
from .serializers import MeetingRoomSerializer
from django.utils.dateparse import parse_datetime

@api_view(['POST'])
def book_room(request, room_id):
    room = MeetingRoom.objects.get(id=room_id)
    start_time = parse_datetime(request.data.get('start_time'))
    end_time = parse_datetime(request.data.get('end_time'))

    if not start_time or not end_time or start_time >= end_time:
        return Response({"error": "Invalid time range"}, status=400)

    conflict = BookingHistory.objects.filter(
        room=room, start_time__lt=end_time, end_time__gt=start_time
    ).exists()

    if conflict:
        return Response({"error": "Room is not available for this time"}, status=400)

    BookingHistory.objects.create(room=room, start_time=start_time, end_time=end_time)
    room.is_available = False
    room.save()
    return Response({"message": "Room booked successfully"}, status=201)

@api_view(['GET'])
def available_rooms(request):
    rooms = MeetingRoom.objects.filter(is_available=True)
    serializer = MeetingRoomSerializer(rooms, many=True)
    return Response(serializer.data)
