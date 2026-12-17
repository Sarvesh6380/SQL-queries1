from rest_framework import viewsets
from .models import GymMember
from .serializers import GymMemberSerializer


class GymMemberViewSet(viewsets.ModelViewSet):
    queryset = GymMember.objects.order_by("-date_of_joining", "name")
    serializer_class = GymMemberSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        category = self.request.query_params.get("membership_type")
        if category:
            qs = qs.filter(membership_type=category)
        return qs