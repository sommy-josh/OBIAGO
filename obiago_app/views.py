from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from datetime import date
from .models import Attendance, Student
from .permissions import IsTeacher
from .serializers import AttendanceSerializer


# @api_view(["GET"])
# def home(request):
#     return Response({
#         "api": "http://127.0.0.1:8000/api",
#         "mark": "http://127.0.0.1:8000/api/mark",
#         "mine": "http://127.0.0.1:8000/api/mine",
#     })

@api_view(["POST"])
@permission_classes([IsAuthenticated, IsTeacher])
def mark_attendance(request):
    today = date.today()
    records = request.data.get("records")

    for record in records:
        Attendance.objects.update_or_create(
            student_id=record["student_id"],
            date=today,
            defaults={"status": record["status"]},
        )

    return Response({"message": "Attendance marked successfully"})



@api_view(["GET"])
@permission_classes([IsAuthenticated])
def my_attendance(request):
    try:
        student = request.user.student
    except:
        return Response({"error": "Not a student"}, status=403)

    attendance = Attendance.objects.filter(student=student)
    serializer = AttendanceSerializer(attendance, many=True)
    return Response(serializer.data)
