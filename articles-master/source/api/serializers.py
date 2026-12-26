from rest_framework import serializers

from webapp.models import Publication


class PublicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publication
        fields = ('id', 'title', 'content', 'status', 'author_id', 'created_at', 'updated_at')
        read_only_fields = ('status',)
