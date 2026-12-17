from rest_framework import viewsets
from .models import Member, MembershipPlan
from .serializers import MemberSerializer, MembershipPlanSerializer


class MembershipPlanViewSet(viewsets.ModelViewSet):
    queryset = MembershipPlan.objects.order_by("plan_name")
    serializer_class = MembershipPlanSerializer


class MemberViewSet(viewsets.ModelViewSet):
    queryset = Member.objects.select_related("plan").order_by("full_name")
    serializer_class = MemberSerializer