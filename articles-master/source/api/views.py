import json
from http import HTTPStatus

from django.http import JsonResponse
from django.shortcuts import render
from django.views import View
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response


from api.serializers import PublicationSerializer
from webapp.models import Publication


class PublicationView(APIView):
    def get(self, request, *args, **kwargs):
        publications = Publication.objects.all()
        serializer = PublicationSerializer(publications, many=True)
        return Response(serializer.data)

    def post(self, request, *args, **kwargs):
        serializer = PublicationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(author_id=1)
            return Response(serializer.data)
        else:
            return Response(serializer.errors, status=HTTPStatus.BAD_REQUEST)

    def put(self, request, pk, *args, **kwargs):
        publication = get_object_or_404(Publication, pk=pk)
        data = {
            "title": request.data.get("title", publication.title),
            "content": request.data.get("content", publication.content),
        }
        serializer = PublicationSerializer(publication, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=HTTPStatus.OK)
        return Response(serializer.errors, status=HTTPStatus.BAD_REQUEST)

    def delete(self, request, pk, *args, **kwargs):
        publication = get_object_or_404(Publication, pk=pk)
        publication_pk = publication.pk
        publication.delete()
        return Response({"pk": publication_pk}, status=HTTPStatus.NO_CONTENT)

