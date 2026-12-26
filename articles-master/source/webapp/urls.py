from django.urls import path
from webapp.views import IndexView, PublicationCreateView, PublicationLikeView, PublicationView, PublicationUpdateView, PublicationDeleteView
from webapp.views.publication_views import TestView, get_token_view, PublicationApiView

app_name = 'webapp'

urlpatterns = [
    path('', IndexView.as_view(), name='publication_list'),
    path('publication/add/', PublicationCreateView.as_view(), name='publication_create'),
    path('publication/<int:pk>/', PublicationView.as_view(), name='publication_view'),
    path('publication/<int:pk>/update/', PublicationUpdateView.as_view(), name='publication_update'),
    path('publication/<int:pk>/delete/', PublicationDeleteView.as_view(), name='publication_delete'),
    path('get-token/', get_token_view, name='get_token'),
    path("publication/<int:pk>/likes/", PublicationLikeView.as_view(), name="likes"),

    path('publication/', PublicationApiView.as_view(), name='publication_api')
]
