from django.urls import path, include

from api.views import PublicationView

urlpatterns = [
    path('publications/', PublicationView.as_view(), name='publication-list'),
]