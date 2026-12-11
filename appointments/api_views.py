from rest_framework.permissions import IsAuthenticated
from appointments.serializers import AppointmentSlotSerializer
from rest_framework import generics
from .models import AppointmentSlot

class AppointmentSlotApiView(generics.ListCreateAPIView):
    serializer_class = AppointmentSlotSerializer
    queryset = AppointmentSlot.objects.all()
    # permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = super().get_queryset()
        date = self.request.query_params.get("date")
        print(date)
        if date:
            qs = qs.filter(date=date).exclude(is_booked=True)
        return qs
