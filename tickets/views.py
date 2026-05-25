from django.shortcuts import render
from rest_framework import viewsets
from .serializers import TicketSerializer
from rest_framework.permissions import IsAuthenticated
# Create your views here.
from .models import Ticket

class TicketViewSet(viewsets.ModelViewSet):
    serializer_class=TicketSerializer
    permission_classes=[IsAuthenticated]

    queryset=Ticket.objects.select_related('creator','assignee').all()
    def perform_create(self,serializer):
        serializer.save(creator=self.request.user)
