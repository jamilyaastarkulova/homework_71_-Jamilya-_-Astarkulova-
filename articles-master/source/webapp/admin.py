from django.contrib import admin
from webapp.models import Publication

@admin.register(Publication)
class PublicationAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'content')
    # list_filter = ('author',)
    search_fields = ('title', 'content')
    fields = ('id', 'title', 'content',)
    readonly_fields = ('id',)
