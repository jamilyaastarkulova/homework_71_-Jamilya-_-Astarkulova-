import json
from http import HTTPStatus

from django.http import JsonResponse
from django.shortcuts import render
from django.views import View
from rest_framework.views import APIView
from rest_framework.response import Response


from api.serializers import ArticleSerializer
from webapp.models import Article


class ArticleView(APIView):
    def get(self, request, *args, **kwargs):
        articles = Article.objects.all()
        serializer = ArticleSerializer(articles, many=True)
        return Response(serializer.data)

    def post(self, request, *args, **kwargs):
        serializer = ArticleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(author_id=1)
            return Response(serializer.data)
        else:
            return Response(serializer.errors, status=HTTPStatus.BAD_REQUEST)

    def put(self, request, pk, *args, **kwargs):
        article = get_object_or_404(Article, pk=pk)
        data = {
            "title": request.data.get("title", article.title),
            "content": request.data.get("content", article.content),
        }
        serializer = ArticleSerializer(article, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=HTTPStatus.OK)
        return Response(serializer.errors, status=HTTPStatus.BAD_REQUEST)

    def delete(self, request, pk, *args, **kwargs):
        article = get_object_or_404(Article, pk=pk)
        article_pk = article.pk
        article.delete()
        return Response({"pk": article_pk}, status=HTTPStatus.NO_CONTENT)

