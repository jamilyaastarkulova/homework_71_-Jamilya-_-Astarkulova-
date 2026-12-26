import json
from http import HTTPStatus
from urllib.parse import urlencode

from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.db.models import Q
from django.http import JsonResponse, HttpResponse, HttpResponseNotAllowed
from django.urls import reverse, reverse_lazy
from django.views import View
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.shortcuts import get_object_or_404
from webapp.forms import PublicationForm, SimpleSearchForm
from webapp.models import Publication


class IndexView(ListView):
    template_name = 'publication/index.html'
    context_object_name = 'publications'
    model = Publication
    paginate_by = 3
    paginate_orphans = 3

    def get_search_form(self):
        return SimpleSearchForm(self.request.GET)

    def get_search_value(self):
        if self.form.is_valid():
            return self.form.cleaned_data['search']
        return None

    def get(self, request, *args, **kwargs):
        self.form = self.get_search_form()
        self.search_value = self.get_search_value()
        return super().get(request, *args, **kwargs)

    def get_context_data(self, *args, **kwargs):
        context = super().get_context_data(*args, **kwargs)
        context['form'] = self.form
        if self.search_value:
            context['query'] = urlencode({'search': self.search_value})
            context['search'] = self.search_value
        return context

    def get_queryset(self):
        queryset = super().get_queryset()
        if self.search_value:
            query = (Q(title__icontains=self.search_value) |
                     Q(content__icontains=self.search_value) |
                     Q(author__icontains=self.search_value))
            queryset = queryset.filter(query)
        return queryset

class PublicationView(DetailView):
    template_name = 'publication/view.html'
    model = Publication

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class PublicationCreateView(LoginRequiredMixin, CreateView):
    template_name = 'publication/create.html'
    model = Publication
    form_class = PublicationForm

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('webapp:publication_view', kwargs={'pk': self.object.pk})


class PublicationUpdateView(PermissionRequiredMixin, UpdateView):
    template_name = 'publication/update.html'
    model = Publication
    form_class = PublicationForm
    permission_required = 'webapp.change_publication'

    def has_permission(self):
        return super().has_permission() or self.get_object().author == self.request.user

    def get_success_url(self):
        return reverse('webapp:publication_view', kwargs={'pk': self.object.pk})


class PublicationDeleteView(PermissionRequiredMixin, DeleteView):
    template_name = 'publication/delete.html'
    model = Publication
    success_url = reverse_lazy('webapp:publication_list')
    permission_required = 'webapp.delete_publication'


class TestView(View):
    def get(self, request, *args, **kwargs):
        answer = {'test': 123, 'qwe': 'Text'}

        print(args)
        print(kwargs)
        print(self.request.user)
        if self.request.body:
            print(self.request.body)
            answer['body'] = json.loads(self.request.body)
        return JsonResponse(answer)

    def post(self, request, *args, **kwargs):
        answer = {'test': 123, 'qwe': 'Text'}

        print(args)
        print(kwargs)
        print(self.request.user)
        if self.request.body:
            print(self.request.body)
            answer['body'] = json.loads(self.request.body)
        return JsonResponse(answer)


@ensure_csrf_cookie
def get_token_view(request, *args, **kwargs):
    if request.method == 'GET':
        return HttpResponse()
    return HttpResponseNotAllowed('Only GET request are allowed')


class PublicationApiView(View):
    def get(self, request, *args, **kwargs):
        fields = ('id', 'title', 'content', 'author', 'status', 'created_at', 'updated_at')
        publications = Publication.objects.values(*fields)
        return JsonResponse(list(publications), safe=False)

    def post(self, request, *args, **kwargs):
        if request.body:
            data = json.loads(request.body)
            publication = Publication.objects.create(**data)
            data['id'] = publication.id
            return JsonResponse(data, status=HTTPStatus.CREATED)
        else:
            return JsonResponse({'error': 'No data provided'}, status=HTTPStatus.BAD_REQUEST)

class PublicationLikeView(View):
    def get(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return JsonResponse({"error": "Forbidden"}, status=403)
        publication = get_object_or_404(Publication, pk=kwargs.get("pk"))
        if request.user in publication.likes.all():
            publication.likes.remove(request.user)
            liked = False
        else:
            publication.likes.add(request.user)
            liked = True
        return JsonResponse({"count": publication.likes.count(), "liked": liked,})