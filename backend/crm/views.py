from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Contact, ContactPerson, Activity
from .serializers import ContactSerializer, ContactPersonSerializer, ActivitySerializer

from django.db.models import Q


class ContactViewSet(viewsets.ModelViewSet):
    serializer_class = ContactSerializer

    def get_queryset(self):
        queryset = Contact.objects.all()

        search = self.request.query_params.get('search')
        contact_type = self.request.query_params.get('type')
        status = self.request.query_params.get('status')

        if search:
            queryset = queryset.filter(
                Q(code__icontains=search) |
                Q(company_name__icontains=search) |
                Q(full_name__icontains=search) |
                Q(email__icontains=search) |
                Q(phone__icontains=search)
            )

        if contact_type:
            queryset = queryset.filter(contact_type=contact_type)

        if status:
            queryset = queryset.filter(status=status)

        return queryset

    @action(detail=True, methods=['get'])
    def persons(self, request, pk=None):
        persons = ContactPerson.objects.filter(contact_id=pk)

        serializer = ContactPersonSerializer(
            persons,
            many=True
        )

        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def activities(self, request, pk=None):

        activities = Activity.objects.filter(
            contact_id=pk
        )

        activity_type = request.query_params.get(
            'activity_type'
        )

        status = request.query_params.get(
            'status'
        )

        if activity_type:
            activities = activities.filter(
                activity_type=activity_type
            )

        if status:
            activities = activities.filter(
                status=status
            )

        activities = activities.order_by(
            '-activity_date',
            '-activity_time'
        )

        serializer = ActivitySerializer(
            activities,
            many=True
        )

        return Response(serializer.data)

class ContactPersonViewSet(viewsets.ModelViewSet):
    queryset = ContactPerson.objects.all()
    serializer_class = ContactPersonSerializer


class ActivityViewSet(viewsets.ModelViewSet):
    serializer_class = ActivitySerializer

    def get_queryset(self):
        queryset = Activity.objects.all().order_by(
            '-activity_date',
            '-activity_time'
        )

        contact_id = self.request.query_params.get(
            'contact_id'
        )

        activity_type = self.request.query_params.get(
            'activity_type'
        )

        status = self.request.query_params.get(
            'status'
        )

        if contact_id:
            queryset = queryset.filter(
                contact_id=contact_id
            )

        if activity_type:
            queryset = queryset.filter(
                activity_type=activity_type
            )

        if status:
            queryset = queryset.filter(
                status=status
            )

        return queryset