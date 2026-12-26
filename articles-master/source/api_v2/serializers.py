from rest_framework import serializers

from webapp.models import Publication


class PublicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publication
        fields = ('id', 'title', 'content', 'author_id')

