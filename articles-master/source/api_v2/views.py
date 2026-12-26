from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated, SAFE_METHODS, IsAuthenticatedOrReadOnly

from webapp.models import Publication
from api_v2.serializers import PublicationSerializer

class PublicationViewSet(viewsets.ModelViewSet):
    # permission_classes = [IsAuthenticated]
    permission_classes = [IsAuthenticatedOrReadOnly]
    queryset = Publication.objects.all()
    serializer_class = PublicationSerializer

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    # def get_permissions(self):
    #     if self.request.method in SAFE_METHODS:
    #         return []
    #
    #     return super().get_permissions()

